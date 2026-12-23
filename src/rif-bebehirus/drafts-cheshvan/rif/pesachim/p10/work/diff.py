import re,sys,difflib
raw=open('/home/claude/rif/pesachim/p10/raw10.txt').read()
raw=re.sub(r'@@[^\n]*','',raw)
raw=re.sub(r'\[\[BB:[^\]]*\]\]','',raw)
raw=re.sub(r"\[\[B:(גמ'|מתני')\]\]",'',raw)
raw=re.sub(r'\[\[B:([^\]]*)\]\]',r'\1',raw)
raw=raw.replace('(יין)','YAYIN')
raw=re.sub(r'\([^)]*\)','',raw)
raw=raw.replace('YAYIN','(יין)')
raw=re.sub(r'^U ','',raw,flags=re.M)
mine=open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/rif/pesachim/p10/rif10.txt').read()
L=[]
for l in mine.split('\n'):
    if l.startswith(('@','#','%','&')): continue
    l=re.sub(r'<<[^>]*>>','',l); l=re.sub(r'\^\^.*$','',l)
    l=re.sub(r'\{[^}]*\}','',l)
    l=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',l)
    l=l.replace('**','')
    L.append(l)
mine='\n'.join(L)
def tok(t):
    t=re.sub(r'[,;:.?!\-–]',' ',t)
    t=t.replace('"',' ').replace("'",' ')  # normalize
    return t.split()
a=tok(raw); b=tok(mine)
print(len(a),len(b))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op," ".join(a[max(0,i1-4):i1]),"[[",' '.join(a[i1:i2]),'||',' '.join(b[j1:j2]))
