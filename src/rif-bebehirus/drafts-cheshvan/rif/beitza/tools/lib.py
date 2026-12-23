import re,os
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
SAF={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
_c={}
def sa(ch):
    if ch in _c: return _c[ch]
    t=open(SP+SAF[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t); S={}
    for i in range(1,len(sim),2):
        b=re.sub(r'<i [^>]*></i>','',sim[i+1]); b=re.sub(r'<[^>]+>','',b)
        segs=re.split(r'(?:^|\n)\((\S{1,3})\) ',b)
        for j in range(1,len(segs),2): S[(sim[i].strip(),segs[j])]=segs[j+1].strip()
    _c[ch]=S; return S
def rm(f):
    k='rm'+f
    if k in _c: return _c[k]
    t=open(SP+'rmb_all/הלכות '+f+'.txt',encoding='utf-8').read()
    t=re.sub(r'[֑-ׇ]','',t)
    ch=re.split(r'<h2>פרק (\S+)</h2>',t); R={}
    for i in range(1,len(ch),2):
        b=re.sub(r'<[^>]+>','',ch[i+1]); segs=re.split(r'(?:^|\n)\((\S{1,3})\) ',b)
        for j in range(1,len(segs),2): R[(ch[i],segs[j])]=segs[j+1].strip()
    _c[k]=R; return R
