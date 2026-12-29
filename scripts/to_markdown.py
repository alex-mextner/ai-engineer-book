#!/usr/bin/env python3
"""Главы в обычном markdown: для text-lint и чтения на GitHub.
Запуск: python3 scripts/to_markdown.py [папка]   По умолчанию build/markdown."""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
target = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "build" / "markdown"
target.mkdir(parents=True, exist_ok=True)
for path in sorted((root / "chapters").glob("*.txt")):
    o=[];L=path.read_text(encoding='utf-8').split('\n');i=0
    while i<len(L):
        l=L[i]
        if l.startswith('```'):
            o.append('```python' if l!='```' else '```'); i+=1
            while L[i]!='```': o.append(L[i]); i+=1
            o.append('```')
        elif l.startswith('::') and len(l)>2:
            k,_,t=l[2:].partition(' '); o+=['> **'+(t or 'Источники')+'**','>'];i+=1
            while L[i]!='::': o+=['> '+L[i],'>']; i+=1
        elif l.startswith('@'): o.append('*'+l.split(' | ')[-1]+'*')
        elif re.match(r'\|[\d.|]+\|$',l): 
            i+=1; h=L[i]; o+=[h,'|'+'---|'*(h.count('|')-1)]
        else: o.append(l)
        i+=1
    (target / (path.stem + '.md')).write_text('\n'.join(o), encoding='utf-8')
