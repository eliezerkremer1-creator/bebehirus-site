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
    # split ONLY at line-initial "(X) " so inline parentheses (Rema sources) are kept
    parts=re.split(r'(?m)^\((\S{1,3})\) ',body)
    return [(parts[i],' '.join(parts[i+1].split())) for i in range(1,len(parts),2)]
@functools.lru_cache(None)
def rm_load(h):
    t=open(S+'rmb_all/הלכות '+h+'.txt',encoding='utf-8').read()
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
HEB={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def h2n(h): return sum(HEB[c] for c in h if c in HEB)
def n2h(n):
    out=''
    for c,v in sorted(HEB.items(),key=lambda x:-x[1]):
        while n>=v:
            if n in (15,16): break
            out+=c; n-=v
        if n in (15,16): out+='ט'+('ו' if n==15 else 'ז'); n=0
    return out
