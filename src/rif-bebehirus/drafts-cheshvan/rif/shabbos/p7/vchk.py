import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
rs=re.sub(r'<[^>]+>','',open(S+'/rashi_shabbos.txt',encoding='utf-8').read()).replace("''",'"')
rs=re.sub(r'\s+',' ',rs)
NK=re.compile(r'[֑-ׇ]')
src=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',open(S+'/sa_oc.txt',encoding='utf-8').read()))
src+=re.sub(r'\s+',' ',NK.sub('',re.sub(r'<[^>]+>','',open(S+'/rmb_שבת.txt',encoding='utf-8').read())))
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read()
    n=0
    for dh,tx in re.findall(r'<<(.+?)\|(.+?)>>',t):
        n+=1
        if tx not in rs: print(f,'RASHI TEXT NOT FOUND:',dh,'|',tx[:60])
        if dh not in rs: print(f,'DH not found:',dh)
    for l in t.split('\n'):
        if l.startswith('%'):
            lash=l[1:].split('|')[0]
            print(f,'HAGAHA', 'OK' if lash in src else 'NOT FOUND', lash[:40])
    print(f,n,'rashi checked')
