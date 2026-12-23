import re,glob,os
GV=dict(zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
def gem(x): return sum(GV.get(c,0) for c in x)
files=[l.strip() for i in range(1,11) for l in open(f'tmp/src_{i}.txt') if l.strip()]+sorted(glob.glob('yd/data/*.txt'))+sorted(glob.glob('eh/data/*.txt'))+sorted(glob.glob('cm/data/*.txt'))
bad=[]
for f in files:
    gs=[];sa=[];insa=False
    for l in open(f):
        if l.startswith('#SA'): insa=True
        if l.startswith('#SIMAN') or (l.startswith('#T') and gs): pass
        if not insa and l.startswith('#G'):
            x=l.split()[1] if len(l.split())>1 else '-'
            gs.append(None if x=='-' else re.sub(r'[^א-ת]','',x))
        if insa:
            m=re.match(r'S \(([א-ת]+)\)',l)
            if m: sa.append(m.group(1))
    firstg={}
    for i,g in enumerate(gs):
        if g and g not in firstg: firstg[g]=i
    ks=[]
    for u in sa:
        if u in firstg: k=firstg[u]
        else:
            sm=[x for x in firstg if gem(x)<gem(u)]; k=firstg[max(sm,key=gem)] if sm else 0
        ks.append(k)
    if any(ks[i]>ks[i+1] for i in range(len(ks)-1)): bad.append(f)
print(len(files),len(bad)); print(bad[:15])
