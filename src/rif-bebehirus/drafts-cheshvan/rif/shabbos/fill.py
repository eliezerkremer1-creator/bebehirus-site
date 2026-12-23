import re,sys
# usage: fill.py rashi.txt in.src out.txt
R=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf-8')]
s=open(sys.argv[2],encoding='utf-8').read()
def rep(m):
    n=int(m.group(1)); parts=R[n-1].split(' | ',2)
    dh=re.sub(r"^(מתני'|גמ')\s*","",parts[1].strip()).replace("''",'"')
    tx=parts[2].strip().replace("''",'"')
    if '<' in dh+tx or '{' in dh+tx: print('WARN html in rashi',n)
    return '<<'+dh+'|'+tx+'>>'
s=re.sub(r'<<#(\d+)>>',rep,s)
open(sys.argv[3],'w',encoding='utf-8').write(s)
