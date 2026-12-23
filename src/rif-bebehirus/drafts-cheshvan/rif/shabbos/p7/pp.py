import re,sys
src,rf,out=sys.argv[1:4]
R=open(rf,encoding='utf-8').read().split('\n')
def ent(n):
    t=R[int(n)-1].split(' | ',1)[1]
    dh,tx=t.split('. ',1)
    dh=re.sub(r"^(מתני'|גמ') ",'',dh)
    return '<<'+dh.replace("''",'"')+'|'+tx.replace("''",'"')+'>>'
s=open(src,encoding='utf-8').read()
s=re.sub(r'<<(\d+)>>',lambda m:ent(m.group(1)),s)
open(out,'w',encoding='utf-8').write(s)
