import re,sys,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def strip(t):
    t=re.sub(r'<i data-commentator[^>]*></i>','',t)
    t=re.sub(r'<br>',' ',t)
    t=re.sub(r'<[^>]+>','',t)
    return re.sub(r'[֑-ׇ]','',t)
SAF={'אה':'sa_אבן העזר.txt','יד':'sa_yd.txt','חמ':'sa_חושן משפט.txt','אח':'sa_oc.txt'}
def sa_load(ch):
    t=open(S+SAF[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t); d={}
    for i in range(1,len(sim),2):
        d[sim[i].strip()]=strip(sim[i+1])
    return d
def seifim(body):
    return [(m.group(1),m.group(2).strip()) for m in re.finditer(r'(?m)^\((\S{1,3})\) ?(.*?)(?=\n\(\S{1,3}\) |\Z)',body,re.S)]
def rm_load(h):
    import os,glob
    p=S+'rmb_all/הלכות '+h+'.txt'
    if not os.path.exists(p): p=sorted(glob.glob(S+'rmb_all/הלכות '+h+'*.txt'))[0]
    t=open(p,encoding='utf-8').read()
    ch=re.split(r'<h2>פרק ([^<]*)</h2>',t); d={}
    for i in range(1,len(ch),2): d[ch[i].strip()]=strip(ch[i+1])
    return d
def rashi_load(m):
    t=open(S+'rashi_all/'+m+'.txt',encoding='utf-8').read()
    parts=re.split(r'<h3>דף ([^<]*)</h3>',t); d={}
    for i in range(1,len(parts),2): d[parts[i].strip()]=parts[i+1]
    return d
cmd=sys.argv[1]
if cmd=='sa':
    d=sa_load(sys.argv[2]); b=d[sys.argv[3]]
    if len(sys.argv)>4:
        for k,v in seifim(b):
            if k in sys.argv[4:]: print('('+k+')',v,'\n')
    else: print(b)
elif cmd=='rm':
    d=rm_load(sys.argv[2]); b=d[sys.argv[3]]
    if len(sys.argv)>4:
        for k,v in seifim(b):
            if k in sys.argv[4:]: print('('+k+')',v,'\n')
    else: print(b)
elif cmd=='safind':  # ch regex...
    d=sa_load(sys.argv[2])
    for s,b in d.items():
        for k,v in seifim(b):
            if all(re.search(x,v) for x in sys.argv[3:]): print(s,k,'::',v[:400],'\n')
elif cmd=='rmfind':  # hilchos(comma) regex...
    for h in sys.argv[2].split(','):
        d=rm_load(h)
        for p,b in d.items():
            for k,v in seifim(b):
                if all(re.search(x,v) for x in sys.argv[3:]): print(h,p,k,'::',v[:400],'\n')
elif cmd=='rashi':  # masechta amud...
    d=rashi_load(sys.argv[2])
    for a in sys.argv[3:]:
        print('=====',a)
        for m in re.finditer(r'<b>(.*?)</b>(.*?)(?=<b>|$)',d[a],re.S):
            print('['+m.group(1).replace("''",'"')+']'+m.group(2).replace("''",'"').strip())
