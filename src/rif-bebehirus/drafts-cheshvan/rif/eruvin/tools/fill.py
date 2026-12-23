import re,sys
# fill.py rashi.txt in.src out.txt
R={}
for l in open(sys.argv[1],encoding='utf-8'):
    p=l.rstrip('\n').split(' | ',3)
    if len(p)==4: R[p[0]]=p
s=open(sys.argv[2],encoding='utf-8').read()
def rep(m):
    n,daf,dh,tx=R[m.group(1)]
    dh=re.sub(r"^(מתני'|גמ')\s*","",dh.strip()).replace("''",'"')
    tx=tx.strip().replace("''",'"')
    if '<' in dh+tx or '{' in dh+tx: print('WARN html in rashi',n)
    return '<<'+dh+'|'+tx+'>>'
s=re.sub(r'<<#(\d+)>>',rep,s)
def g(x):
    x=x.strip()
    if len(x)==1: return x+"'"
    return x[:-1]+'"'+x[-1]
CH={'SA':'שו"ע','SAyd':'שו"ע יו"ד','SAeh':'שו"ע אה"ע','SAcm':'שו"ע חו"מ'}
def sa(m):
    c,si,se=m.group(1),m.group(2),m.group(3)
    se=','.join('-'.join(g(x) for x in p.split('-')) for p in se.split(','))
    return CH[c]+' '+g(si)+' '+se
s=re.sub(r'\b(SA|SAyd|SAeh|SAcm) (\S+?):(\S+)',sa,s)
s=s.replace('RM ','רמב"ם ')
if re.search(r'PH\d|,X\b|<<#',s): print('WARN placeholders left')
open(sys.argv[3],'w',encoding='utf-8').write(s)
