import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def heb(n):
    out='';
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק')]:
        while n>=v: out+=c; n-=v
    if n==15: return out+'טו'
    if n==16: return out+'טז'
    for v,c in [(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: out+=c; n-=v
    return out
t=open(S+'sa_oc.txt').read()
sim=re.split(r'<h2>(סימן [^<]*)</h2>',t)
D={sim[i].split()[1]:sim[i+1] for i in range(1,len(sim),2)}
for a in sys.argv[1:]:
    s,se=a.split(':'); b=D[heb(int(s))]
    if se=='*': print(a,'::',b); continue
    parts=re.split(r'<b>\s*\(?([א-ת]{1,3})\)?\s*</b>|\n(?=\()',b)
    raw=re.sub(r'<[^>]+>','',b)
    m=re.search(r'(?:^|\s)\('+heb(int(se))+r'\)(.*?)(?=\s\([א-ת]{1,3}\)\s|$)',raw,re.S)
    print(a,'::',m.group(1).strip() if m else 'NONE'); print()
