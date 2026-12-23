import re,sys
sys.path.insert(0,'/home/claude/rif/beitza/tools')
from rs import load
# usage: cand.py raw.txt dafFrom dafTo   (daf numbers as ints)
HEB={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100}
def num(s): return sum(HEB.get(c,0) for c in s)
def norm(t):
    t=re.sub(r'<[^>]+>',' ',t); t=t.replace("''",'"')
    t=re.sub(r'[.,:;?!()\[\]\-]',' ',t); return ' '+' '.join(t.split())+' '
raw=norm(open(sys.argv[1],encoding='utf-8').read())
a,b=int(sys.argv[2]),int(sys.argv[3])
import os; D=load(os.environ.get('MAS','יומא'))
for k,L in D.items():
    n=num(k[:-1])
    if n<a or n>b: continue
    for i,(dh,tx) in enumerate(L):
        d=re.sub(r"^(מתני'|גמ'|גמרא|מתניתין)\s*","",dh); d=re.sub(r"\s*וכו'?$","",d)
        d=norm(d)
        if len(d.split())>=1 and d in raw:
            print(f"{k}#{i} [{dh}] {tx[:150]}")
