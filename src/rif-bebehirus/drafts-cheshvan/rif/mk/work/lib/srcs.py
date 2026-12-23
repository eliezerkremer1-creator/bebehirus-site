import re
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
FILES={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
ab='אבגדהוזחטיכלמנסעפצקרשת'; val=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]
def toheb(n):
    out=''
    for v,c in sorted(zip(val,ab),reverse=True):
        while n>=v:
            if n in(15,16): out+= 'טו' if n==15 else 'טז'; n=0; break
            out+=c; n-=v
    return out
def seq_split(body):
    """split '(א) ... (ב) ...' sequentially"""
    R={}; pos=0; n=1
    m=body.find('(%s) '%toheb(1))
    if m<0: return R
    starts=[]
    while True:
        lab='(%s) '%toheb(n)
        i=body.find(lab,pos)
        if i<0:
            lab2='(%s) '%toheb(n+1); i2=body.find(lab2,pos)
            if i2<0: break
            n+=1; lab=lab2; i=i2
        starts.append((toheb(n),i,len(lab))); pos=i+len(lab); n+=1
    for k,(lab,i,l) in enumerate(starts):
        end=starts[k+1][1] if k+1<len(starts) else len(body)
        R[lab]=body[i+l:end].strip()
    return R
_sa={}
def sa_load(ch):
    if ch in _sa: return _sa[ch]
    t=open(SP+FILES[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t)
    S={}
    for i in range(1,len(sim),2):
        body=re.sub(r'<i [^>]*></i>','',sim[i+1]); body=re.sub(r'<[^>]+>','',body)
        for k,v in seq_split(body).items(): S[(sim[i].strip(),k)]=v
    _sa[ch]=S; return S
_rm={}
def rm_load(h):
    if h in _rm: return _rm[h]
    t=open(SP+'rmb_all/הלכות '+h+'.txt',encoding='utf-8').read()
    t=re.sub(r'[֑-ׇ]','',t)
    ch=re.split(r'<h2>פרק (\S+)</h2>',t)
    R={}
    for i in range(1,len(ch),2):
        b=re.sub(r'<[^>]+>','',ch[i+1])
        for k,v in seq_split(b).items(): R[(ch[i],k)]=v
    _rm[h]=R; return R
