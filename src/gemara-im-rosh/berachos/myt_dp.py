import json,glob,re,sys
kn=json.load(open('in/kn.json'))
M={}
for f in sorted(glob.glob('rc/mm_*.json'),key=lambda f:int(re.search(r'(\d+)',f.split('/')[-1]).group(1))):
    d=json.load(open(f))
    for m in d['marks']: M.setdefault(int(m.get('perek') or 1),[]).append((d['page'],m))
def W(s): return set(w for w in re.sub(r'[^\u05d0-\u05ea ]',' ',s.replace('"','')).split() if len(w)>1)
def sc(n,m):
    a=W(n.get('dh','')); b=W(m.get('after',''))|W(m.get('before',''))
    return len(a&b)/max(1,min(len(a),4))
for p in map(int,sys.argv[1].split(',')):
    N=[x for x in kn if x['perek']==p]; K=M[p]; G=-0.6
    n,k=len(N),len(K); S=[[0]*(k+1) for _ in range(n+1)]; B=[[None]*(k+1) for _ in range(n+1)]
    for i in range(1,n+1): S[i][0]=i*G; B[i][0]='u'
    for j in range(1,k+1): S[0][j]=j*G; B[0][j]='l'
    for i in range(1,n+1):
        for j in range(1,k+1):
            c=[(S[i-1][j-1]+sc(N[i-1],K[j-1][1]),'d'),(S[i-1][j]+G,'u'),(S[i][j-1]+G,'l')]
            S[i][j],B[i][j]=max(c)
    i,j=n,k; pairs=[]
    while i or j:
        b=B[i][j]
        if b=='d': pairs.append((i-1,j-1)); i-=1; j-=1
        elif b=='u': pairs.append((i-1,None)); i-=1
        else: pairs.append((None,j-1)); j-=1
    pairs.reverse(); low=0
    for a,b in pairs:
        if a is None or b is None or sc(N[a],K[b][1])==0:
            low+=1
            print(p,a,b, N[a]['dh'][:30] if a is not None else '-', '|', (K[b][0],K[b][1]['l'],K[b][1].get('after','')[:30]) if b is not None else '-')
    print('perek',p,'pairs',len(pairs),'zero/gap',low)
    if '--write' in sys.argv:
        for a,b in pairs:
            if a is not None and b is not None:
                x=N[a]; m=K[b][1]; x['ol']=x['l']; x['l']=m['l']; x['kb']=m.get('before',''); x['ka']=m.get('after',''); x['pg']=K[b][0]
if '--write' in sys.argv: json.dump(kn,open('in/kn.json','w',encoding='utf-8'),ensure_ascii=False)
