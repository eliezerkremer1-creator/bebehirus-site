import re,sys,difflib
def strip_rif(t):
    t=re.sub(r'<<[^>]*>>','',t); t=re.sub(r'\^\^.*','',t)
    t=re.sub(r'^%.*$','',t,flags=re.M); t=re.sub(r'^[@#].*$','',t,flags=re.M)
    t=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',t); t=re.sub(r'\{[^}]*\}','',t)
    return t
def strip_raw(t):
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'^[@#][^ \n]*','',t,flags=re.M)
    t=t.replace('#משנה:','').replace('#גמרא:','')
    t=re.sub(r'\((?:דף)[^)]*\)','',t)
    return t
def toks(t):
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r'[^א-ת"\' ]',' ',t)
    return [w.strip('"\'') for w in t.split() if w.strip('"\'')]
A=toks(strip_raw(open(sys.argv[1]).read())); B=toks(strip_rif(open(sys.argv[2]).read()))
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
n=0
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        n+=1
        if len(sys.argv)>3: print(op,' '.join(A[max(0,i1-3):i1]),'[',' '.join(A[i1:i2]),'] => [',' '.join(B[j1:j2]),']')
print('DIFFS',n,len(A),len(B))
