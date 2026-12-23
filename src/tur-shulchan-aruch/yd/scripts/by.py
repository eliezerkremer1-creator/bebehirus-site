import re,sys
def heb(n):
    o='';
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: o+=c;n-=v
    return o.replace('יה','טו').replace('יו','טז')
L=open('/home/claude/tur/yd/src/בית יוסף.txt').read().split('\n')
idx=[(i,re.sub(r'<[^>]+>','',l).replace('סימן','').strip()) for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]
s=int(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 400
for j,(i,h) in enumerate(idx):
    if re.sub(r'[^א-ת]','',h)==heb(s):
        e=idx[j+1][0] if j+1<len(idx) else len(L)
        t=re.sub(r'<[^>]+>',' ',' '.join(L[i:e])); t=re.sub(r'\s+',' ',t)
        for p in re.split(r'סעיף קטן [א-ת]+',t)[1:]: print(' •',p.strip()[:n])
        break
else: print('notfound',heb(s))
