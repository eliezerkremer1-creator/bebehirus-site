# בונה את גוף הקונטרס בשני מעברים: הראשון לחישוב מספרי העמודים של ההפניות, השני סופי
import json, re, sys, fitz
sys.path.insert(0,'/home/claude/yd18/flow')
from render18 import build_body, make
M = json.load(open('model.json')); seifim = json.load(open('seifim.json'))
joins = tuple(json.load(open('joins.json')))
body = build_body(M, seifim, joins)
make(body, 'pass1.pdf')
where = {k: v['page'] for k, v in fitz.open('pass1.pdf').resolve_names().items()}
OFF = 2  # השער הוא עמוד 1
def setpg(m):
    a = m.group(1)
    return f'href="#{a}"><span class="pg"> (עמוד {where[a] + OFF})</span>' if a in where else f'href="#{a}"><span class="pg"></span>'
body2 = re.sub(r'href="#([^"]+)"><span class="pg"> \(עמוד 00\)</span>', setpg, body)
make(body2, 'body.pdf')
where = {k: v['page'] for k, v in fitz.open('body.pdf').resolve_names().items()}
json.dump(where, open('where.json','w'))
print('pages', fitz.open('body.pdf').page_count)
