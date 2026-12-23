import sys,re,os
from rs import load
D=load(os.environ.get('MAS','יומא'))
HEB={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100}
def num(s): return sum(HEB.get(c,0) for c in s)
a,b=int(sys.argv[1]),int(sys.argv[2])
W=int(os.environ.get('W','400'))
for kw in sys.argv[3:]:
    for k,L in D.items():
        if not a<=num(k[:-1])<=b: continue
        for i,(dh,tx) in enumerate(L):
            if kw in dh: print(f'{k}#{i} <<{dh}|{tx[:W]}>>')
