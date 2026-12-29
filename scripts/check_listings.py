#!/usr/bin/env python3
"""Правило из code-ext-book: после каждого листинга длиннее четырёх строк идёт пояснение.
Запуск: check_listings.py глава.md ...   Код выхода 1, если пояснений не хватает."""
import re, sys
bad = 0
for path in sys.argv[1:]:
    lines, i = open(path, encoding="utf-8").read().split("\n"), 0
    while i < len(lines):
        if lines[i].startswith("```"):
            start, j = i, i + 1
            while j < len(lines) and not lines[j].startswith("```"): j += 1
            k = j + 1
            while k < len(lines) and not lines[k].strip(): k += 1
            after = lines[k] if k < len(lines) else ""
            if j - start > 5 and (not after or re.match(r"(#|```[a-z]|\||>)", after)):
                bad += 1; print(f"{path}:{start + 1}: листинг на {j - start - 1} строк без пояснения")
            i = j
        i += 1
sys.exit(1 if bad else 0)
