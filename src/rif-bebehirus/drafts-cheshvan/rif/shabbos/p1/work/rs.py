import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def load(mas='שבת'):
    t=open(SP+'rashi_all/'+mas+'.txt',encoding='utf-8').read()
    parts=re.split(r'<h3>דף (\S+) - (\S)</h3>',t)
    D={}
    for i in range(1,len(parts),3):
        key=parts[i]+('.' if parts[i+1]=='א' else ':')
        body=parts[i+2]
        body=re.sub(r'<h2>.*?</h2>','',body)
        items=re.findall(r'<b>(.*?)</b>\s*(.*?)(?=<b>|$)',body,re.S)
        L=[]
        for dh,tx in items:
            dh=re.sub(r'<[^>]+>','',dh).replace("''",'"').strip()
            tx=re.sub(r'<[^>]+>','',tx).replace("''",'"').strip()
            if tx.startswith('.'): tx=tx[1:].strip()
            L.append((dh,tx))
        D[key]=L
    return D
if __name__=='__main__':
    import os
    D=load(os.environ.get('MAS','שבת'))
    full='-f' in sys.argv
    args=[a for a in sys.argv[1:] if a!='-f']
    kw=None
    for a in args:
        if a.startswith('='): kw=a[1:]; continue
        for i,(dh,tx) in enumerate(D[a]):
            if kw and kw not in dh and kw not in tx: continue
            print(f'{a}#{i} <<{dh}|{tx if full else tx[:110]}>>')
def g(*keys):
    import os
    D=load(os.environ.get('MAS','שבת'))
    for k in keys:
        a,i=k.split('#'); dh,tx=D[a][int(i)]
        print(f'{k} <<{dh}|{tx}>>')
