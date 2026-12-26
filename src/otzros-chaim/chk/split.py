# מפצל כל קטע לזוגות תיבה → פתיחתה
import json,re,collections,functools
L=json.load(open('chk/pairs.json',encoding='utf8'))
cl=lambda w:re.sub(r'[^א-ת]','',w); fin=str.maketrans('ךםןףץ','כמנפצ')
def sc(a,bs):
    x=cl(a).translate(fin); y=[cl(b).translate(fin) for b in bs]
    if not y: return -3
    if len(y)==1 and x==y[0]: return 5
    if not x: return -2
    s=0.0; j=0   # letters of a consumed greedily along the words
    w=''.join(y)
    # initials
    ini=0
    pos=0
    for b in y:
        k=0
        while pos<len(x) and k<len(b) and x[pos]==b[k]: pos+=1;k+=1
        if k: ini+=1
    s=3*pos/len(x)+2*ini/len(y)-0.3*(len(y)-1)
    if len(y)==1 and pos<len(x): s-=0.5
    return s
out=[]
for k,a,b,pre,post,_,_ in L:
    A,B=a.split(),b.split()
    if not A or not B: out.append((k,a,b,pre,post)); continue
    if len(A)==1: out.append((k,a,b,pre,post)); continue
    @functools.lru_cache(None)
    def f(i,j):
        if i==len(A): return (0,()) if j==len(B) else (-99,())
        best=(-999,())
        for e in range(j,min(len(B),j+9)+1):
            r=f(i+1,e); v=sc(A[i],B[j:e])+r[0]
            if v>best[0]: best=(v,((j,e),)+r[1])
        return best
    if len(A)>60: out.append((k,a,b,pre,post)); continue
    for i,(j,e) in enumerate(f(0,0)[1]):
        if cl(A[i])==cl(''.join(B[j:e])) and '"' not in A[i]: continue
        out.append((k,A[i],' '.join(B[j:e]),(pre+' '+' '.join(B[:j])).split()[-6:] and ' '.join((pre+' '+' '.join(B[:j])).split()[-6:]),' '.join((' '.join(B[e:])+' '+post).split()[:7])))
json.dump(out,open('chk/split.json','w'),ensure_ascii=False)
g=collections.defaultdict(collections.Counter)
nn=lambda s:re.sub(r'[.,:;()\[\]?!]','',s)
for k,a,b,*_ in out: g[nn(a)][nn(b)]+=1
print(len(out),len(g),sum(len(v) for v in g.values()))
with open('chk/u.txt','w') as F:
    for a in sorted(g,key=lambda a:(cl(a),a)): F.write(a+' → '+' | '.join(f'{b}×{c}' if c>1 else b for b,c in g[a].most_common())+'\n')
