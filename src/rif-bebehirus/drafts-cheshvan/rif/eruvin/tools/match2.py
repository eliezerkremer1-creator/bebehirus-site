import re,sys
V={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100}
def dn(s): return sum(V.get(c,0) for c in s)
def norm(t):
    t=re.sub(r'<[^>]+>',' ',t); t=t.replace("''",'"')
    t=re.sub(r'\([^)]*\)',' ',t)
    t=re.sub(r'[^א-ת"\' ]',' ',t)
    return [w.replace('"','').replace("'",'') for w in t.split()]
raw=open(sys.argv[1],encoding='utf-8').read().split('\n')
start=int(sys.argv[3])
R=[l.split(' | ',3) for l in open(sys.argv[2],encoding='utf-8').read().split('\n')]
RR=[]
for n,daf,dh,tx in R:
    a,b=daf.split(' - '); pos=dn(a)*2+(0 if b=='א' else 1)
    d=re.sub(r"^(מתני'|גמ'|גמרא)\s*","",dh.replace("''",'"')).split("וכו'")[0]
    dw=norm(d)
    if not dw or (len(dw)==1 and len(dw[0])<5): continue
    RR.append((n,daf,pos,dh,tx,dw))
cur=start
for l in raw:
    ln,body=l.split(' ',1)
    # split body at daf refs, track
    parts=re.split(r'\(דף (\S+?)([.:])\)',body)
    segs=[(cur,parts[0])]
    for i in range(1,len(parts),3):
        cur=dn(parts[i])*2+(0 if parts[i+1]=='.' else 1); segs.append((cur,parts[i+2]))
    for p,s in segs:
        w=norm(s)
        for n,daf,pos,dh,tx,dw in RR:
            if not (p-2<=pos<=p+3): continue
            k=len(dw)
            if any(w[i:i+k]==dw for i in range(len(w)-k+1)):
                print(f"{ln}\t#{n}\t{daf}\t{dh}\t[{len(tx)}] {tx[:110]}")
