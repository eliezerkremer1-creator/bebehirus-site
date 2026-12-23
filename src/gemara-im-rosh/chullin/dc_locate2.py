import json,re
F=json.load(open('flow.json')); S=F['S'];G=F['G']
def norm(s): return re.sub(r'[^א-ת]|[וי]','',re.sub(r'<[^>]+>','',s))
txt='';idx=[];sim=[];cur=None;per=[]
for t in S:
    if 'class="siman"' in t['h']: cur=re.sub(r'<[^>]+>','',t['h']).strip(); continue
    n=norm(t['h']); txt+=n; idx+=[t['a']]*len(n); sim+=[cur]*len(n)
    per+=[G[min(t['a'],len(G)-1)]['perek']]*len(n)
d=json.load(open('dc_notes.json'))
def cands(dh,p):
    dh=re.sub(r"\b(וכו|כו)'?",'',dh); k=norm(dh)
    keys=[k] if len(k)>=4 else []
    if len(k)>14: keys+= [k[:12],k[-12:]]
    res=[]
    for kk in keys:
        res=[m.start() for m in re.finditer(re.escape(kk),txt) if per[m.start()]==p]
        if res: return res,kk==k
    return [],False
out=[]
for p in (1,2,3,4,5,6,7,8,10,11,12):
    xs=[x for x in d if x['perek']==p]
    C=[cands(x['dh'],p) for x in xs]
    # DP: best chain, weight 2 full / 1 partial, choose position
    best={}  # (i,pos)->(score,prev)
    states=[]
    for i,(cs,full) in enumerate(C):
        w=2 if full else 1
        for pos in cs:
            sc=w;pr=None
            for (j,pp),(s0,_) in best.items():
                if j<i and pp<=pos and s0+w>sc: sc=s0+w;pr=(j,pp)
            best[(i,pos)]=(sc,pr)
    k=max(best,key=lambda z:best[z][0]); chosen={}
    while k: chosen[k[0]]=k[1]; k=best[k][1]
    last=None
    for i,x in enumerate(xs):
        pos=chosen.get(i)
        if pos is None:
            nxt=next((chosen[j] for j in range(i+1,len(xs)) if j in chosen),None)
            pos=last if last is not None else nxt
            x['ok']=False
        else: x['ok']=True
        last=pos
        x['amud']=G[min(idx[pos],len(G)-1)]['amud']; x['siman']=sim[pos]
    print(p,len(xs),'matched',len(chosen))
    out+=xs
json.dump(out,open('dc_amud3.json','w'),ensure_ascii=False,indent=0)
for p in (1,2,3,4,5,6,7,8,10,11,12):
    s=[]
    for x in out:
        if x['perek']!=p: continue
        key=(x['amud'],x['siman'])
        if not s or s[-1][0]!=key: s.append([key,x['l'],1])
        else: s[-1][2]+=1
    print(p,' '.join(f"{a}/{si}({l}x{n})" for (a,si),l,n in s))
