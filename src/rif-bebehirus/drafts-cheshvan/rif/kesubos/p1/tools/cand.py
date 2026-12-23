import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
HEB={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100}
def h2n(h): return sum(HEB[c] for c in h if c in HEB)
INV=sorted(HEB.items(),key=lambda x:-x[1])
def n2h(n):
    out='';
    for c,v in INV:
        while n>=v:
            if n in (15,16) and v==10: break
            out+=c; n-=v
        if n in(15,16): out+='ט'+('ו' if n==15 else 'ז'); n=0
    return out
mas=sys.argv[2] if len(sys.argv)>2 else 'כתובות'
R=rashi_load(mas)
def norm(t):
    t=re.sub(r"^(מתני'|גמ'|גמרא)\s*",'',t)
    t=re.sub(r"\s*(וכו'|כו'|וגו')\s*",' ',t)
    t=re.sub(r'[^א-ת" \']',' ',t)
    return ' '.join(t.split())
cur=None
lines=open(sys.argv[1],encoding='utf-8').read().split('\n')
for i,l in enumerate(lines,1):
    for m in re.finditer(r'\{(?:מכילתין )?דף (\S+?)([.:])',l):
        cur=(h2n(m.group(1)),1 if m.group(2)=='.' else 2)
    if cur is None or l.startswith(('@','#','%')): continue
    if '<<' in l: continue
    body=norm(re.sub(r'\[\[[^|]*\|','',l).replace(']]',''))
    pos=(cur[0]*2+cur[1]-1)
    for q in range(pos-2,pos+3):
        a=f"{n2h(q//2+ (0))} - {'א' if q%2==0 else 'ב'}"
        if a not in R: continue
        for dh,txt in R[a]:
            nd=norm(dh)
            if len(nd)<3: continue
            if (' '+nd+' ') in (' '+body+' ') and (len(nd.split())>1 or len(nd)>4):
                print(f"{i}\t{a}\t[{dh}] {txt[:110]}")
