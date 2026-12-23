# usage: check.py raw mine rashifile
import re,difflib,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
raw,mine,rf=sys.argv[1:4]
BOOKS='שיר|משלי|ישעיה|ישעיהו|שמות|שמואל|במדבר|ויקרא|דף|חולין|יומא|בכורות'
def toks(t):
    t=re.sub(r'<i data-commentator[^>]*></i>','',t); t=re.sub(r'<sup[^>]*>.*?</sup>','',t)
    t=re.sub(r'<b>סליקו[^<]*</b>','',t)
    t=re.sub(r'<h2>[^<]*</h2>','',t)
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'\((?:'+BOOKS+r')[^)]*\)','',t)
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r"\bגמ'|\bמתני'?",' ',t)
    t=re.sub(r'[^א-ת"\'()\[\] ]',' ',t)
    t=t.replace('"','').replace("'",'')
    return t.split()
L=[];rashi=[];hag=[]
for ln in open(mine).read().split('\n'):
    if ln.startswith('@') or not ln.strip(): continue
    if ln.startswith('%'): hag.append(ln[1:]); continue
    if ln.startswith('#'): continue
    rashi+=re.findall(r'<<(.+?)\|(.+?)>>',ln)
    ln=re.sub(r'<<.*?>>','',ln); ln=re.sub(r'\^\^.*$','',ln); ln=re.sub(r'\{.*?\}','',ln)
    ln=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',ln); ln=ln.replace('**','')
    L.append(ln)
A=toks(open(raw).read()); B=toks(' '.join(L))
sm=difflib.SequenceMatcher(None,A,B,autojunk=False); n=0
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        n+=1; print(op,' '.join(A[max(0,i1-3):i1]),'[',' '.join(A[i1:i2]),'] => [',' '.join(B[j1:j2]),']')
print(n,'text diffs;',len(A),'words')
def norm(x): return re.sub(r'\s+',' ',x.replace("''",'"')).strip()
R=norm(open(rf).read())
bad=[dh for dh,tx in rashi if norm(tx) not in R]
print('rashi',len(rashi),'bad',bad)
for h in hag:
    tx=h.split('|')[0]
    srcs=' '.join(norm(open(f).read()) for f in sys.argv[4:])
    print('HAG', 'OK' if norm(tx) in srcs else 'NOT FOUND', tx[:40])
