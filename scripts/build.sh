#!/usr/bin/env bash
# Собрать PDF. Листинги книги выполняются при сборке.
set -euo pipefail
cd "$(dirname "$0")/.."
uv run --locked python build_book.py
echo "Готово: ai-engineer-handbook-ru.pdf"
