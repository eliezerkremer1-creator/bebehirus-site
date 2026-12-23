import re,difflib,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
L=open(S+'/rifall/ריף ברכות.txt').read().split('\n')
otz='\n'.join(L[519:])
otz=re.sub(r'<i data-commentator[^>]*></i>','',otz)
otz=re.sub(r'<sup[^>]*>.*?</sup>','',otz)
otz=re.sub(r'<h2>[^<]*</h2>',' ',otz)
otz=re.sub(r'<[^>]+>',' ',otz)
otz=re.sub(r'\((?:דף|ב"מ|מנחות)[^)]*\)',' ',otz)
def strip_rif(t):
    out=[]
    for ln in t.split('\n'):
        if ln.startswith(('@','%','&')): continue
        if ln.startswith('#'):
            ln=ln[1:]
            if ln.startswith(('משנה','גמרא')): continue
        ln=ln.lstrip('!')
        ln=re.sub(r'\^\^.*','',ln)
        ln=re.sub(r'<<[^>]*>>','',ln)
        ln=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',ln)
        ln=re.sub(r'\{[^}]*\}','',ln)
        ln=ln.replace('**','')
        out.append(ln)
    return '\n'.join(out)
def norm(w):
    w=w.replace('״','"').replace('׳',"'")
    w=re.sub(r'[^א-ת]','',w)
    return w
SKIP={'גמ','מתני','גט'}
def toks(t): return [norm(w) for w in t.split() if norm(w) and norm(w) not in SKIP]
rif=strip_rif(open(sys.argv[1]).read())
pr=open('/home/claude/rif/p9/work/print_rif.txt').read()
pr=re.sub(r'^=== .*$','',pr,flags=re.M)
pr=pr.split('הרואה  -פרר! תשיעי',1)[1]
A=toks(otz); B=toks(rif); C=toks(pr)
def d(X,Y,nx,ny):
    print('#####',nx,'vs',ny)
    sm=difflib.SequenceMatcher(None,X,Y,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': print(op,' '.join(X[max(0,i1-3):i1]),'[',' '.join(X[i1:i2]),'] -> [',' '.join(Y[j1:j2]),']')
d(A,B,'OTZ','RIF9'); d(C,B,'PRINT','RIF9')
