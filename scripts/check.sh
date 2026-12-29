#!/usr/bin/env bash
# После каждого длинного листинга должно идти пояснение.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/to_markdown.py
python3 scripts/check_listings.py build/markdown/*.md
