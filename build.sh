#!/usr/bin/env bash
set -euo pipefail

python3 scripts/build.py

echo "Build complete: dist/index.html"
