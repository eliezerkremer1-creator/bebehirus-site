#!/usr/bin/env python3
# pgchk.py body.html -> render and report any Rashi/hagaha note that is not on the same page as its marker
import re, sys
from weasyprint import HTML
h = open(sys.argv[1], encoding='utf-8').read()
h = re.sub(r'<sup class="rc">(\d+)</sup>', r'<sup class="rc" id="c\1">\1</sup>', h)
doc = HTML(string=h).render()
calls, notes = {}, {}
for i, pg in enumerate(doc.pages):
    def walk(b, infn):
        el = getattr(b, "element", None)
        fa = infn or (b.__class__.__name__ == "FootnoteAreaBox")
        if el is not None and el.get("id"):
            x = el.get("id")
            if fa and re.fullmatch(r"[rh]\d+", x): notes.setdefault(x, set()).add(i)
            if not fa and re.fullmatch(r"(c|hm)\d+", x): calls.setdefault(x, set()).add(i)
        for c in getattr(b, "children", []) or []:
            walk(c, fa)
    walk(pg._page_box, False)
bad = []
for c, ps in calls.items():
    n = ("r" + c[1:]) if c.startswith("c") else ("h" + c[2:])
    if notes.get(n) != ps: bad.append((c, sorted(ps), sorted(notes.get(n, []))))
missing = [n for n in notes if ("c" + n[1:] if n[0] == 'r' else "hm" + n[1:]) not in calls]
print(sys.argv[1], 'pages', len(doc.pages), 'markers', len(calls), 'notes', len(notes), 'OFFPAGE', bad, 'ORPHAN', missing)
