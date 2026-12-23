import re,sys,glob
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rmb_all/'
def load(f):
    t=open(SP+'הלכות '+f+'.txt',encoding='utf-8').read()
    t=re.sub(r'[֑-ׇ]','',t)
    ch=re.split(r'<h2>פרק (\S+)</h2>',t)
    R={}
    for i in range(1,len(ch),2):
        b=re.sub(r'<[^>]+>','',ch[i+1])
        segs=re.split(r'\((\S{1,3})\) ',b)
        for j in range(1,len(segs),2): R[(ch[i],segs[j])]=segs[j+1].strip()
    return R
if __name__=='__main__':
    f=sys.argv[1]
    if f=='*':
        fs=[x.split('הלכות ',1)[1][:-4] for x in glob.glob(SP+'הלכות *.txt')]
    else: fs=[f]
    for f in fs:
        R=load(f)
        if sys.argv[2]=='-k':
            for (c,h),tx in R.items():
                if all(k in tx for k in sys.argv[3:]): print(f,f'{c},{h} ::',tx[:300]); print()
        else:
            for a in sys.argv[2:]:
                c,h=a.split(','); print(a,'::',R.get((c,h))); print()
