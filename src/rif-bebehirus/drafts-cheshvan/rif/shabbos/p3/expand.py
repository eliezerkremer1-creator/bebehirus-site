import re,sys
sys.path.insert(0,'/home/claude/rif/shabbos/p3')
from rashi import D
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
t=open(S+'/sa_oc.txt',encoding='utf-8').read()
sim=re.split(r'<h2>סימן ([^<]*)</h2>',t)
SA={sim[i].strip():re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',sim[i+1])) for i in range(1,len(sim),2)}
src,out=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rash(m):
    parts=m.group(1).split('#')
    daf,dh=parts[0],parts[1]; cut=parts[2] if len(parts)>2 else None
    n=1
    if '@' in dh: dh,n=dh.split('@'); n=int(n)
    hits=[(a,b) for a,b in D[daf] if a.replace("''",'"')==dh]
    if len(hits)<n: sys.exit('RASHI NOT FOUND %s|%s'%(daf,dh))
    a,b=hits[n-1]
    a=a.replace("''",'"'); b=b.replace("''",'"')
    if cut:
        i=b.index(cut); b=b[:i+len(cut)]
    a=re.sub(r"^(מתני'|גמ')\s*","",a)
    return '<<%s|%s>>'%(a,b)
s=re.sub(r'<<([^|>]+?)>>',rash,s)
def hag(m):
    _,si,st,en=m.group(1).split('#')
    T=SA[si]; i=T.index(st); j=T.index(en,i)+len(en)
    return '%'+T[i:j].strip()+'|'+m.group(2)
s=re.sub(r'^%(SA#[^|]+)\|(.*)$',hag,s,flags=re.M)
s=re.sub(r' -$','\u00a0-',s,flags=re.M)
open(out,'w',encoding='utf-8').write(s)
print('ok')
