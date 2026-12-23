import re,functools
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def strip(t):
    t=re.sub(r'<i data-commentator[^>]*></i>','',t)
    t=re.sub(r'<br>',' ',t)
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'[֑-ׇ]','',t)
    t=t.replace('‎','')
    return re.sub(r'[ \t]+',' ',t)
SAF={'אה':'sa_אבן העזר.txt','יד':'sa_yd.txt','חמ':'sa_חושן משפט.txt','אח':'sa_oc.txt'}
@functools.lru_cache(None)
def sa_load(ch):
    t=open(S+SAF[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t); d={}
    for i in range(1,len(sim),2): d[sim[i].strip()]=strip(sim[i+1])
    return d
def seifim(body):
    return [(m.group(1),m.group(2).strip()) for m in re.finditer(r'(?m)^\((\S{1,3})\) ?(.*?)(?=\n\(\S{1,3}\) |\Z)',body,re.S)]
@functools.lru_cache(None)
def rm_load(h):
    import os,glob
    p=S+'rmb_all/הלכות '+h+'.txt'
    if not os.path.exists(p): p=sorted(glob.glob(S+'rmb_all/הלכות '+h+'*.txt'))[0]
    t=open(p,encoding='utf-8').read()
    ch=re.split(r'<h2>פרק ([^<]*)</h2>',t); d={}
    for i in range(1,len(ch),2): d[ch[i].strip()]=strip(ch[i+1])
    return d
def sa_seif(ch,s,se):
    for k,v in seifim(sa_load(ch)[s]):
        if k==se: return v
def rm_hal(h,p,ha):
    for k,v in seifim(rm_load(h)[p]):
        if k==ha: return v
@functools.lru_cache(None)
def rashi_load(m):
    t=open(S+'rashi_all/'+m+'.txt',encoding='utf-8').read()
    parts=re.split(r'<h3>דף ([^<]*)</h3>',t); d={}
    for i in range(1,len(parts),2):
        body=re.sub(r'\{<small>.*?</small>\}','',parts[i+1],flags=re.S)
        body=re.sub(r'<h2>.*?</h2>','',body)
        d[parts[i].strip()]=[(a.strip().replace("''",'"'),re.sub(r"<[^>]+>","",re.sub(r"\s+"," ",b)).strip().replace("''",chr(34))) for a,b in re.findall(r'<b>(.*?)</b>\.?(.*?)(?=<b>|$)',body,re.S)]
    return d
def rashi_list(m,amud): return rashi_load(m)[amud]
