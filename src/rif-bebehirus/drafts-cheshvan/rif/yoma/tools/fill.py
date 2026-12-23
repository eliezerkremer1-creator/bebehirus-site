import re,sys
sys.path.insert(0,'/home/claude/rif/yoma/tools')
from rs import load
# fill.py MAS src out
mas,src,out=sys.argv[1:4]
C={}
def get(m,key):
    if m not in C: C[m]=load(m)
    daf,i=key.split('#'); return C[m][daf][int(i)]
s=open(src,encoding='utf-8').read()
def rep(m):
    k=m.group(1); cut=None
    if '~' in k: k,cut=k.split('~',1)
    if ':' in k.split('#')[0][:-1] and not re.match(r'^[א-ת]+[.:]#',k):
        mm,key=k.split(':',1)
    else: mm,key=mas,k
    dh,tx=get(mm,key)
    dh=re.sub(r"^(מתני'|גמ'|גמרא)\s*","",dh.strip())
    if '<' in dh+tx or '|' in dh+tx or '>' in dh+tx: print('WARN',k,dh,tx[:50])
    tx=tx.strip()
    if cut:
        assert cut in tx,(k,cut); tx=tx[:tx.index(cut)].strip(); assert tx,(k,'EMPTY after cut')
    return '<<'+dh+'|'+tx+'>>'
s=re.sub(r'<<@([^>]+?)>>',rep,s)
open(out,'w',encoding='utf-8').write(s)
print('ok')
