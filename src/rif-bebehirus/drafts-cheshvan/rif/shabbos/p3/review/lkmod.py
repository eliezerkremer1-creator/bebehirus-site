#!/usr/bin/env python3
# lookup tool: 
#  lk.py sa <oc|yd|eh|cm> <siman> [seif]          (numbers arabic or hebrew)
#  lk.py sag <oc|yd|eh|cm> <regex> [regex...]       search seifim (all must match)
#  lk.py rmb <hilchos-substr> <perek> [halacha]
#  lk.py rmbg <hilchos-substr|*> <regex> [regex...]
#  lk.py rashi <masechta> <regex>   (search dibburim)
import re,sys,os,glob,functools,signal
signal.signal(signal.SIGPIPE,signal.SIG_DFL)
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
SAF={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
V={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400,'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90}
def h2i(s):
    s=re.sub(r'[^א-ת]','',s); return sum(V.get(c,0) for c in s)
def num(s): return int(s) if s.isdigit() else h2i(s)
def clean(t):
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t)
    return t
@functools.lru_cache(None)
def sa(ch):
    t=open(os.path.join(S,SAF[ch])).read()
    parts=re.split(r'<h2>סימן ([^<]*)</h2>',t); D={}
    for i in range(1,len(parts),2):
        D[h2i(parts[i].split()[0])]=clean(parts[i+1])
    return D
def seifs(body):
    out={}
    for m in re.finditer(r'(?m)^\((\S{1,4})\)(.*?)(?=^\(\S{1,4}\)|\Z)',body,re.S):
        out[h2i(m.group(1))]=m.group(2).strip()
    return out
@functools.lru_cache(None)
def rmbfile(sub):
    fs=[f for f in glob.glob(S+'/rmb_all/*.txt') if sub in os.path.basename(f)]
    if not fs: sys.exit('no rmb file '+sub)
    fs.sort(key=len); return fs[0]
@functools.lru_cache(None)
def rmb(sub):
    t=open(rmbfile(sub)).read(); parts=re.split(r'<h2>פרק ([^<]*)</h2>',t); D={}
    for i in range(1,len(parts),2): D[h2i(parts[i])]=seifs(clean(parts[i+1]))
    return D
