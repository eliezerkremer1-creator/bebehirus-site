import re,glob
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def clean(x):
    x=re.sub(r'<[^>]+>','',x); x=re.sub(r'[֑-ׇ]','',x); return x.replace('‎','').replace('‏','')
C=''.join(clean(open(f).read()) for f in [S+'sa_oc.txt',S+'sa_yd.txt',S+'sa_אבן העזר.txt',S+'sa_חושן משפט.txt',S+'tur_oc.txt']+glob.glob(S+'rmb_all/*.txt'))
def n(x): return re.sub(r'\s+',' ',x)
Cn=n(C)
for i,l in enumerate(open('rif9.txt').read().split('\n'),1):
    if not l.startswith('%'): continue
    lash,mm=l[1:].split('|',1)
    ok=n(lash) in Cn
    qs=re.findall(r'"([^"]{12,})"',mm)
    bad=[q for q in qs if n(q) not in Cn]
    print(i,'LASHON',ok,'quotes-bad:',bad)
