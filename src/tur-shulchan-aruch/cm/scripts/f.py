import sys,re
m,*ws=sys.argv[1:]
d=None
for l in open(f'plain_{m}.txt'):
    h=re.search(r'דף [^ <]+',l)
    if '<h' in l and h: d=h.group(); continue
    for w in ws:
        if re.search(w,l): print(d,w,'|',l[max(0,l.find(w[:4])-40):][:120].strip())
