import re,sys,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
F={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
HEB=dict(zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
def num(s):
    s=s.replace('"','').replace("'",'')
    if s.isdigit(): return int(s)
    return sum(HEB.get(c,0) for c in s)
def clean(t):
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<small>','',t); t=re.sub(r'</small>','',t)
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t); return t
_c={}
def load(k):
    if k in _c: return _c[k]
    path=S+F[k] if k in F else S+'rmb_all/הלכות '+k+'.txt'
    t=open(path,encoding='utf-8').read()
    parts=re.split(r'<h2>(?:סימן|פרק) ([^<]*)</h2>',t)
    D={}
    for i in range(1,len(parts),2):
        sim=num(parts[i].strip())
        seifs={}
        for ln in parts[i+1].split('\n'):
            m=re.match(r'\((\S{1,4})\)\s*(.*)',ln)
            if m: seifs[num(m.group(1))]=clean(m.group(2))
        D[sim]=seifs
    _c[k]=D; return D
if __name__=='__main__':
    a=sys.argv[1:]
    k=a[0]; sim=num(a[1]); rng=a[2] if len(a)>2 else None
    D=load(k)[sim]
    if rng is None: keys=sorted(D)
    elif '-' in rng: x,y=rng.split('-'); keys=[s for s in sorted(D) if num(x)<=s<=num(y)]
    else: keys=[num(rng)]
    for s in keys: print(f'[{k} {a[1]}:{s}]', D.get(s)); print()
