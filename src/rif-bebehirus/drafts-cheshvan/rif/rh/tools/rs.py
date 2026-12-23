import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def load(mas='ראש השנה'):
    t=open(SP+'rashi_all/'+mas+'.txt',encoding='utf-8').read()
    parts=re.split(r'<h3>דף (\S+) - (\S)</h3>',t)
    D={}
    for i in range(1,len(parts),3):
        key=parts[i]+('.' if parts[i+1]=='א' else ':')
        body=re.sub(r'<h2>.*?</h2>','',parts[i+2])
        items=re.findall(r'<b>(.*?)</b>\s*(.*?)(?=<b>|$)',body,re.S)
        L=[]
        for dh,tx in items:
            dh=re.sub(r'<[^>]+>','',dh).replace("''",'"').strip()
            tx=re.sub(r'<[^>]+>','',tx).replace("''",'"').strip()
            if tx.startswith('.'): tx=tx[1:].strip()
            L.append((dh,tx))
        D.setdefault(key,[]).extend(L)
    return D
if __name__=='__main__':
    a=sys.argv[1:]; mas='ראש השנה'
    if a and a[0].startswith('m='): mas=a[0][2:]; a=a[1:]
    D=load(mas)
    for d in a:
        for i,(dh,tx) in enumerate(D.get(d,[])):
            print(f'{d}#{i} <<{dh}|{tx}>>')
