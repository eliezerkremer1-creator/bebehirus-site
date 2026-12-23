import re,sys
# match.py raw.txt rashi.txt  -> candidates: rif line | rashi n | daf | dh | len
def norm(t):
    t=re.sub(r'<[^>]+>',' ',t); t=t.replace("''",'"')
    t=re.sub(r'\([^)]*\)',' ',t)
    t=re.sub(r'[^א-ת"\' ]',' ',t)
    return t.split()
raw=[l for l in open(sys.argv[1],encoding='utf-8').read().split('\n')]
lines=[(l.split(' ',1)[0],norm(l.split(' ',1)[1] if ' ' in l else '')) for l in raw]
R=[l.split(' | ',3) for l in open(sys.argv[2],encoding='utf-8').read().split('\n')]
def strip_q(w): return w.replace('"','').replace("'",'')
for n,daf,dh,tx in R:
    d=re.sub(r"^(מתני'|גמ'|גמרא)\s*","",dh.replace("''",'"'))
    d=d.split("וכו'")[0]
    dw=[strip_q(w) for w in norm(d)]
    if len(dw)<1: continue
    for ln,ws in lines:
        w2=[strip_q(w) for w in ws]
        k=len(dw)
        for i in range(len(w2)-k+1):
            if w2[i:i+k]==dw:
                print(f"{ln}\t#{n}\t{daf}\t{dh}\t[{len(tx)}] {tx[:90]}"); break
