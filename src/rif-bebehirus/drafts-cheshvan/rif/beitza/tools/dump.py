import sys,re
from lib import sa, rm
HEB={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def num(s): return sum(HEB.get(c,0) for c in s)
m=sys.argv[1]
if m=='sa':
    S=sa(sys.argv[2]); a,b=int(sys.argv[3]),int(sys.argv[4])
    for (s,se),t in S.items():
        if a<=num(s)<=b: print(f'[{s}:{se}] {re.sub(chr(10)," ",t)}')
else:
    R=rm(sys.argv[2])
    for (c,h),t in R.items(): print(f'[{c},{h}] {t}')
