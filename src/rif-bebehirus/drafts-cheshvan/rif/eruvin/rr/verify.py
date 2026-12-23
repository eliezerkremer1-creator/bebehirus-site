import sys, re, os
sys.path.insert(0, '/home/claude/rif/rh/p1')
from weasyprint import HTML
from chk import check
h = open(sys.argv[1], encoding='utf-8').read()
n = [0]
def f(m):
    if 'id=' in m.group(0): return m.group(0)
    n[0] += 1
    return '<sup class="rc" id="c%d">' % n[0]
# rashi markers numbered by their text; give id from following number
h = re.sub(r'<sup class="rc">(\d+)</sup>', lambda m: '<sup class="rc" id="c%s">%s</sup>' % (m.group(1), m.group(1)), h)
doc = HTML(string=h, base_url=os.path.dirname(os.path.abspath(sys.argv[1]))).render()
bad = check(doc)
print('PAGES', len(doc.pages), 'OFFPAGE', bad)
