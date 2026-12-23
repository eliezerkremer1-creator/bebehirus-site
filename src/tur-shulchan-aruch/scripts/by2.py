import re,sys
# usage: python3 by2.py eh|cm N [maxchars]
def heb(n):
    o=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: o+=c;n-=v
    return o.replace('יה','טו').replace('יו','טז')
L=open(f'/home/claude/tur/{sys.argv[1]}/src/בית יוסף.txt').read().split('\n')
idx=[(i,re.sub(r'<[^>]+>','',l).replace('סימן','').strip()) for i,l in enumerate(L) if re.match(r'<h3>סימן ',l)]
s=int(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else 10**7
for j,(i,h) in enumerate(idx):
    if sorted(re.sub(r'[^א-ת]','',h))==sorted(heb(s)):
        e=idx[j+1][0] if j+1<len(idx) else len(L)
        for l in L[i:e]:
            t=re.sub(r'<[^>]+>',' ',l).strip()
            if t: print(t[:n])
        break
else: print('notfound',heb(s))
