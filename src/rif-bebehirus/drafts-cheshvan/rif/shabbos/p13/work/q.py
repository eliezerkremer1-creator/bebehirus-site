import re,sys,functools
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
SA={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
def heb(n):
    n=int(n); o=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק')]:
        while n>=v: o+=c; n-=v
    if n==15: return o+'טו'
    if n==16: return o+'טז'
    for v,c in [(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י')]:
        if n>=v: o+=c; n-=v; break
    if n: o+='אבגדהוזחט'[n-1]
    return o
def clean(t):
    t=re.sub(r'<i data-commentator[^>]*></i>','',t); t=re.sub(r'<[^>]+>','',t)
    return re.sub(r'[֑-ׇ]','',t)
@functools.lru_cache(None)
def load(path,hdr):
    t=open(path,encoding='utf-8').read()
    parts=re.split(r'<h2>'+hdr+r' ([^<]*)</h2>',t)
    D={}
    for i in range(1,len(parts),2):
        body=clean(parts[i+1])
        d={}; pos=0; n=1; starts=[]
        while True:
            m=re.compile(r'(?:^|\s)\('+heb(n)+r'\) ').search(body,pos)
            if not m: break
            starts.append((heb(n),m.start(),m.end())); pos=m.end(); n+=1
        for k,(lab,a0,a1) in enumerate(starts):
            d[lab]=body[a1:(starts[k+1][1] if k+1<len(starts) else len(body))].strip()
        D[parts[i].strip()]=d
    return D
def sa(ch,s,se): return load(S+'/'+SA[ch],'סימן').get(heb(s),{}).get(heb(se))
def rmb(h,p,ha):
    f=S+'/rmb_all/'+('הלכות '+h if not h.startswith('הלכות') else h)+'.txt'
    return load(f,'פרק').get(heb(p),{}).get(heb(ha))
def grep(kind,pat,name=None):
    if kind in SA:
        D=load(S+'/'+SA[kind],'סימן'); lab='SA-'+kind
    else:
        D=load(S+'/rmb_all/הלכות '+kind+'.txt','פרק'); lab=kind
    for s,ss in D.items():
        for k,v in ss.items():
            if re.search(pat,v): print(lab,s,k,'::',v[:500]); print()
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='sa':
        for x in a[2:]:
            s,se=x.split(':'); print(f'SA {a[1]} {s}:{se} ::',sa(a[1],s,se)); print()
    elif a[0]=='rmb':
        for x in a[2:]:
            p,h=x.split(':'); print(f'Rambam {a[1]} {p}:{h} ::',rmb(a[1],p,h)); print()
    elif a[0]=='g':
        grep(a[1],a[2])
