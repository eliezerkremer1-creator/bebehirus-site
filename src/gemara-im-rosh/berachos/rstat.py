import json,sys
F=json.load(open('/home/claude/br/flow.json')); R=F['R']
rows=[l.split() for l in open(sys.argv[1]) if ' P ' in l]
tl=ta=0; out=[]
for n,r in enumerate(rows,1):
    f=r[r.index('fin')+1].split('/'); s=r[r.index('st')+1:r.index('st')+5]
    gs,ge=int(s[0]),int(f[0]); rs,re_=int(s[1]),int(f[1])
    lag=sum(1 for t in R[rs:re_] if t['a']<gs); ah=sum(1 for t in R[rs:re_] if t['a']>=ge)
    tl+=lag; ta+=ah; out.append((int(s[3])+1,r[1],r[2],lag,ah,f[3:6]))
print(len(rows),'lag',tl,'ahead',ta); 
if len(rows)<12: print(out)
else: print(sorted(out,key=lambda o:-(o[3]+o[4]))[:12])
