import sys,re
from weasyprint import HTML
doc=HTML(filename=sys.argv[1]).render()
where={}
for i,pg in enumerate(doc.pages):
    def walk(b):
        el=getattr(b,'element',None)
        if el is not None and el.get('id'): where.setdefault(el.get('id'),set()).add(i)
        for c in getattr(b,'children',[]) or []: walk(c)
    walk(pg._page_box)
bad=[]
n=0
for k in where:
    m=re.fullmatch(r'hm(\d+)',k)
    if m:
        n+=1; h='h'+m.group(1)
        if not where[k] <= (where.get(h) or set()): bad.append((k,where[k],where.get(h)))
    m=re.fullmatch(r'c(\d+)',k)
    if m:
        r='r'+m.group(1)
        if not where[k] <= (where.get(r) or set()): bad.append((k,where[k],where.get(r)))
print(sys.argv[1],'pages',len(doc.pages),'hagahot',n,'BAD',bad)
