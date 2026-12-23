# usage: fillr.py src out rashifile  -- replaces <<amud:DH>> with <<DH|exact rashi text>>
import re,sys
src,out,rf=sys.argv[1:4]
R={};cur=''
for ln in open(rf):
    ln=ln.rstrip('\n')
    if ln.startswith('=='):
        m=re.match(r'== דף (\S+) - (\S)',ln); cur=m.group(1)+'-'+m.group(2); continue
    dh,tx=ln[2:].split(' || ',1)
    R.setdefault((cur,dh.strip()),[]).append(tx.strip())
def rep(m):
    a,dh=m.group(1),m.group(2)
    if (a,dh) not in R: sys.exit('MISSING '+a+' '+dh)
    tx=R[(a,dh)][0]
    if '<' in tx or '{' in tx: print('HTML in rashi '+dh)
    d=re.sub(r"^(גמ'|מתני') ",'',dh)
    return '<<'+d.replace("''",'"')+'|'+tx.replace("''",'"')+'>>'
t=re.sub(r'<<([^|<>:]+?):([^|<>]+?)>>',rep,open(src).read())
open(out,'w').write(t); print('rashi notes:',t.count('<<'))
