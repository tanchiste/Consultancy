# APP Consulting PRD

Ce dépôt génère une version web statique du PRD (Product Requirement Document) pour APP Consulting.

## Construire l'app

```bash
./build.sh
```

Le build produit un site statique dans `dist/`.

## Contenu

- `src/prd.md` : la source du PRD en Markdown.
- `src/template.html` : gabarit HTML.
- `src/styles.css` : styles de l'application.
- `scripts/build.py` : générateur statique Markdown → HTML.
