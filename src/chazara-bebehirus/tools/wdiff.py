import sys,re,difflib
def toks(s):
    s=re.sub(r'⟦[^⟧]*⟧','',s); s=s.replace('**','')
    return re.findall(r'\{[^}]*\}|\([^)]*\)|[^\s]+',s)
def norm(t): return t if t.startswith('{') or t.startswith('(') else re.sub(r'[^א-ת״׳\'"\[\]]','',t).strip('״')
c=[norm(t) for t in toks(open(sys.argv[1]).read())]; o=[norm(t) for t in toks(open(sys.argv[2]).read())]
c=[t for t in c if t]; o=[t for t in o if t]
for op,a1,a2,b1,b2 in difflib.SequenceMatcher(None,c,o,autojunk=False).get_opcodes():
    if op!='equal': print(op,' '.join(c[max(0,a1-3):a2+2]),'||',' '.join(o[max(0,b1-3):b2+2]))
