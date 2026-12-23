import re,sys,glob,os
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
SAF={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
def sa(ch):
    t=open(SP+SAF[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t); S={}
    for i in range(1,len(sim),2):
        b=re.sub(r'<i [^>]*></i>','',sim[i+1]); b=re.sub(r'<[^>]+>','',b)
        segs=re.split(r'(?:^|\n)\((\S{1,3})\) ',b)
        for j in range(1,len(segs),2): S[(sim[i].strip(),segs[j])]=segs[j+1].strip()
    return S
def rm(f):
    t=open(SP+'rmb_all/'+f+'.txt',encoding='utf-8').read()
    t=re.sub(r'[֑-ׇ]','',t)
    ch=re.split(r'<h2>פרק (\S+)</h2>',t); R={}
    for i in range(1,len(ch),2):
        b=re.sub(r'<[^>]+>','',ch[i+1]); segs=re.split(r'(?:^|\n)\((\S{1,3})\) ',b)
        for j in range(1,len(segs),2): R[(ch[i],segs[j])]=segs[j+1].strip()
    return R
if __name__!="__main__": raise SystemExit
m=sys.argv[1]; W=int(os.environ.get('W','100000'))
if m=='sa':
    S=sa(sys.argv[2])
    for a in sys.argv[3:]:
        s,se=a.split(':'); print(a,'::',(S.get((s,se)) or 'NONE')[:W]); print()
elif m=='sak':
    S=sa(sys.argv[2])
    for (s,se),tx in S.items():
        if all(k in tx for k in sys.argv[3:]): print(s,se,'::',tx[:W if W<100000 else 250]); print()
elif m=='rm':
    R=rm(sys.argv[2])
    for a in sys.argv[3:]:
        c,h=a.split(','); print(a,'::',(R.get((c,h)) or 'NONE')[:W]); print()
elif m=='rmk':
    fs=[sys.argv[2]] if sys.argv[2]!='*' else [os.path.basename(x)[:-4] for x in glob.glob(SP+'rmb_all/*.txt')]
    for f in fs:
        R=rm(f)
        for (c,h),tx in R.items():
            if all(k in tx for k in sys.argv[3:]): print(f,c,h,'::',tx[:W if W<100000 else 250]); print()
