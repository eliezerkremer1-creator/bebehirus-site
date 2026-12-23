import sys,re
from weasyprint import HTML
d=HTML(filename=sys.argv[1]).render()
pos={}
for pi,pg in enumerate(d.pages):
    def walk(b):
        el=getattr(b,'element',None)
        if el is not None and el.get('id') and re.fullmatch(r'hm?\d+',el.get('id')):
            pos.setdefault(el.get('id'),set()).add(pi+1)
        for c in getattr(b,'children',[]) or []: walk(c)
    walk(pg._page_box)
n=len([k for k in pos if k.startswith('hm')])
bad=[]
for i in range(1,n+1):
    m=pos.get('hm%d'%i); h=pos.get('h%d'%i)
    if m!=h or not m: bad.append((i,m,h))
print(sys.argv[1],len(d.pages),'pages',n,'hagahot','BAD:',bad)
