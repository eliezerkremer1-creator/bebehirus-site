import re
R=open('/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rashi_ber.txt',encoding='utf-8').read()
parts=re.split(r'<h3>(.*?)</h3>',R)
D={}
for i in range(1,len(parts),2):
    k=parts[i].strip().replace('דף ','')
    body=re.sub(r'\{<small>.*?</small>\}','',parts[i+1],flags=re.S)
    D[k]=[(a.strip(),b.strip()) for a,b in re.findall(r'<b>(.*?)</b>\.?(.*?)(?=<b>|$)',body,re.S)]
def get(daf,dh,cut=None):
    for a,b in D[daf]:
        if a.replace("''",'"')==dh:
            b=b.replace("''",'"')
            b=re.sub(r'\s+',' ',b).strip()
            if cut: b=b[:b.index(cut)+len(cut)]
            return b
    raise KeyError((daf,dh))
s=open('rif3src.txt',encoding='utf-8').read()
def rep(m):
    dh=m.group(1); spec=m.group(2).split('|')
    daf=spec[0]; cut=spec[1] if len(spec)>1 else None
    return '<<'+dh+'|'+get(daf,dh,cut)+'>>'
s=re.sub(r'<<([^|<>]+)\|=([^<>]+)>>',rep,s)
open('rif3.txt','w',encoding='utf-8').write(s)
print(s.count('<<'),'rashi')
