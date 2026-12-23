import json,glob,re,sys
exec(open('myt_dp.py').read().split('for p in map')[0])
kn=json.load(open('in/kn.json.pre_align'))
N=[x for x in kn if x['perek']>=2]; K=[]
for p in range(2,10): K+= [(pg,m,p) for pg,m in M[p]]
G=-0.6; n,k=len(N),len(K)
S=[[0.0]*(k+1) for _ in range(n+1)]; B=[[0]*(k+1) for _ in range(n+1)]
for i in range(1,n+1): S[i][0]=i*G; B[i][0]=1
for j in range(1,k+1): S[0][j]=j*G; B[0][j]=2
for i in range(1,n+1):
    Si=S[i]; Sp=S[i-1]; Bi=B[i]; Ni=N[i-1]
    for j in range(1,k+1):
        d=Sp[j-1]+sc(Ni,K[j-1][1]); u=Sp[j]+G; l=Si[j-1]+G
        if d>=u and d>=l: Si[j]=d; Bi[j]=0
        elif u>=l: Si[j]=u; Bi[j]=1
        else: Si[j]=l; Bi[j]=2
i,j=n,k; pr=[]
while i or j:
    b=B[i][j]
    if b==0: pr.append((i-1,j-1)); i-=1; j-=1
    elif b==1: pr.append((i-1,None)); i-=1
    else: pr.append((None,j-1)); j-=1
pr.reverse()
un=[a for a,b in pr if b is None]; um=[b for a,b in pr if a is None]
print('notes',n,'marks',k,'unmatched notes',len(un),'unmatched marks',len(um))
for a in un: print(' NOTE',N[a]['perek'],N[a]['siman'],N[a]['dh'][:40])
for b in um: print(' MARK',K[b][2],K[b][0],K[b][1]['l'],K[b][1].get('after','')[:40])
last=None; chg=0
for a,b in pr:
    if a is None: continue
    x=N[a]
    if b is not None:
        pg,m,p=K[b]; x['ol']=x['l']; x['l']=m['l']; x['kb']=m.get('before',''); x['ka']=m.get('after',''); x['pg']=pg
        if x['perek']!=p: chg+=1; print(' perek',x['perek'],'->',p,x['dh'][:30]); x['perek']=p
        last=x
    elif last:
        x['ol']=x['l']; x['l']=last['l']; x['kb']=last['kb']; x['ka']=last['ka']; x['pg']=last['pg']; x['perek']=last['perek']; x['shared']=1
if '--write' in sys.argv: json.dump(kn,open('in/kn.json','w',encoding='utf-8'),ensure_ascii=False); print('written')
