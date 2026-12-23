import re, pymupdf as f
d=f.open('tex/final.pdf')
P=[re.sub(r'[^א-ת]','',d[i].get_text()) for i in range(len(d))]
info={int(l.split()[0]):l.split()[3] for l in open('tex/main.pinfo')}
ltc=open('tex/main.ltc').read()
bad=0
for t,pg in re.findall(r'\\Toc(?:Sub|Entry) (?:\{[^{}]*\})?\{((?:[^{}]|\{[^{}]*\})*)\}\{\\heb \{(\d+)\}\}', ltc):
    key=re.sub(r'[^א-ת]','',re.sub(r'\\[a-z]+','',t))[:25]; pg=int(pg)
    if not key or info.get(pg)=='cover': continue
    hits=[i+1 for i,p in enumerate(P) if key in p and i>11]
    if pg not in hits: bad+=1; print('MISMATCH',pg,hits[:5],t[:60])
print('bad',bad)
