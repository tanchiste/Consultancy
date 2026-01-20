#!/usr/bin/env python3
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
DIST = ROOT / "dist"

HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")
LIST_RE = re.compile(r"^(\s*)([-*])\s+(.*)$")


def slugify(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9\s-]", "", value.lower())
    return re.sub(r"\s+", "-", cleaned.strip())


def close_paragraph(buffer: list[str], output: list[str]) -> None:
    if not buffer:
        return
    text = " ".join(buffer).strip()
    if text:
        output.append(f"<p>{html.escape(text)}</p>")
    buffer.clear()


def adjust_list_level(target_level: int, current_level: int, output: list[str]) -> int:
    while current_level > target_level:
        output.append("</ul>")
        current_level -= 1
    while current_level < target_level:
        output.append("<ul>")
        current_level += 1
    return current_level


def render_markdown(source: str) -> tuple[str, str]:
    output: list[str] = []
    toc_items: list[str] = []
    paragraph_buffer: list[str] = []
    list_level = 0

    for line in source.splitlines():
        stripped = line.strip()

        heading_match = HEADING_RE.match(stripped)
        list_match = LIST_RE.match(line)

        if stripped == "":
            close_paragraph(paragraph_buffer, output)
            list_level = adjust_list_level(0, list_level, output)
            continue

        if stripped == "---":
            close_paragraph(paragraph_buffer, output)
            list_level = adjust_list_level(0, list_level, output)
            output.append("<hr />")
            continue

        if heading_match:
            close_paragraph(paragraph_buffer, output)
            list_level = adjust_list_level(0, list_level, output)
            level = len(heading_match.group(1))
            text = heading_match.group(2).strip()
            slug = slugify(text)
            output.append(f"<h{level} id=\"{slug}\">{html.escape(text)}</h{level}>")
            if level in (2, 3):
                toc_class = "toc-item toc-item--nested" if level == 3 else "toc-item"
                toc_items.append(
                    f"<a class=\"{toc_class}\" href=\"#{slug}\">{html.escape(text)}</a>"
                )
            continue

        if list_match:
            close_paragraph(paragraph_buffer, output)
            indent = len(list_match.group(1))
            level = indent // 2 + 1
            list_level = adjust_list_level(level, list_level, output)
            item_text = list_match.group(3).strip()
            output.append(f"<li>{html.escape(item_text)}</li>")
            continue

        paragraph_buffer.append(stripped)

    close_paragraph(paragraph_buffer, output)
    list_level = adjust_list_level(0, list_level, output)

    toc_html = "\n".join(
        ["<div class=\"toc-card\">", "<h2 class=\"toc-title\">Table des matières</h2>"]
        + toc_items
        + ["</div>"]
    )

    return "\n".join(output), toc_html


def main() -> None:
    prd_path = SRC / "prd.md"
    template_path = SRC / "template.html"
    styles_path = SRC / "styles.css"

    prd_text = prd_path.read_text(encoding="utf-8")
    template = template_path.read_text(encoding="utf-8")

    content_html, toc_html = render_markdown(prd_text)

    rendered = template.replace("{{content}}", content_html).replace("{{toc}}", toc_html)

    DIST.mkdir(exist_ok=True)
    (DIST / "index.html").write_text(rendered, encoding="utf-8")
    (DIST / "styles.css").write_text(styles_path.read_text(encoding="utf-8"), encoding="utf-8")


if __name__ == "__main__":
    main()
