import re,sys,difflib
raw=open(sys.argv[2],encoding='utf-8').read()
raw=re.sub(r'^\d+ ','',raw,flags=re.M)
raw=re.sub(r"<b><big>(גמ'|מתני')</big></b>",' ',raw)
raw=re.sub(r'<h2>.*?</h2>',' ',raw)
raw=re.sub(r'<b>סליק[^<]*</b>',' ',raw)
raw=re.sub(r'<[^>]+>','',raw)
raw=re.sub(r'\((?:דף [^)]*|[^)]*:[^)]*)\)',' ',raw)
src=open(sys.argv[1],encoding='utf-8').read()
src=re.sub(r'^!?[@#%&].*$','',src,flags=re.M); src=re.sub(r'^!','',src,flags=re.M)
src=re.sub(r'<<.*?>>','',src)
src=re.sub(r'\^\^.*$','',src,flags=re.M)
src=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',src)
src=re.sub(r'\{[^}]*\}',' ',src)
src=src.replace('**','')
def words(t):
    t=t.replace('[','').replace(']','')
    t=re.sub(r'[,.:;?!\-–—"״]',' ',t)
    t=t.replace("'"," '")  # keep geresh attached but normalize
    return [w for w in t.replace(" '","'").split() if w and w!="'"]
a=words(raw); b=words(src)
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
n=0
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        n+=1; print(op,'RAW:',' '.join(a[max(0,i1-3):i2+3]),'|| SRC:',' '.join(b[max(0,j1-3):j2+3]))
print('diffs',n,len(a),len(b))
