# usage: cmp.py rifN.txt firstpage lastpage
import re,sys,json,difflib
d=json.load(open('/home/claude/rif/shabbos/p3/print/ocr.json'))
FIN=str.maketrans('ךםןףץ','כמנפצ')
CONF=str.maketrans('דחזיםסכגטוןך','רהווממבנמוונ')
def toks(s):
  s=s.replace('״','"').replace('׳',"'")
  return [w for w in re.split(r'[^א-ת"\']+',s)]
def norm(w): return re.sub(r'[^א-ת]','',w).translate(FIN)
# OCR stream
O=[]
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
  for li,l in enumerate(d[str(p)]):
    for w in toks(l):
      n=norm(w)
      if n: O.append((n,w,p,li))
# mine
M=[]
for ln_no,ln in enumerate(open(sys.argv[1],encoding='utf-8').read().split('\n'),1):
  if re.match(r'^[@#%]',ln): continue
  ln=re.sub(r'<<.*?>>','',ln); ln=re.sub(r'\^\^.*$','',ln); ln=re.sub(r'\{[^}]*\}',' ',ln)
  ln=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r' \1 ',ln); ln=ln.replace('**','')
  for w in toks(ln):
    n=norm(w)
    if n: M.append((n,w,ln_no))
a=[x[0] for x in M]; b=[x[0] for x in O]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
ops=sm.get_opcodes()
# trim
while ops and ops[0][0]!='equal': ops=ops[1:]
while ops and ops[-1][0]!='equal': ops=ops[:-1]
def conf(x): return x.translate(CONF)
n=0
for op,i1,i2,j1,j2 in ops:
  if op=='equal': continue
  A=''.join(a[i1:i2]); B=''.join(b[j1:j2])
  if A==B: continue
  if conf(A)==conf(B): continue
  # skip tiny OCR char noise: same length, <=1 diff and not at word edge
  if len(A)==len(B) and sum(x!=y for x,y in zip(conf(A),conf(B)))==1 and i2-i1==1:
    k=[i for i,(x,y) in enumerate(zip(conf(A),conf(B))) if x!=y][0]
    if 0<k<len(A)-1: continue
  n+=1
  ln=M[i1][2] if i1<len(M) else M[-1][2]
  pg=O[j1][2] if j1<len(O) else O[-1][2]
  ctxA=' '.join(x[1] for x in M[max(0,i1-2):i2+2]); ctxB=' '.join(x[1] for x in O[max(0,j1-2):j2+2])
  print(f"L{ln} p{pg}: {op} MINE[{' '.join(x[1] for x in M[i1:i2])}] PRINT[{' '.join(x[1] for x in O[j1:j2])[:80]}]  ctx: {' '.join(x[1] for x in M[max(0,i1-2):i2+2])}")
print('cands',n,'mine',len(M),'ocr',len(O),file=sys.stderr)
