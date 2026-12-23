import re,sys,difflib
raw,mine=sys.argv[1],sys.argv[2]
def toks(s):
    out=[]
    for w in s.split():
        w=w.strip('.,:;!?-–—"״()[]{}׃')
        if w: out.append(w.replace('״','"'))
    return out
r=open(raw,encoding='utf-8').read()
r=re.sub(r'<h2>[^<]*</h2>','',r)
r=re.sub(r'<b>סליקו[^<]*</b>','',r)
r=re.sub(r'<b><big>(מתני\'|גמ\')</big></b>','',r)
r=re.sub(r'<[^>]+>','',r)
r=re.sub(r'\(דף [^)]*\)','',r)
r=re.sub(r'\([^)()]{0,25}:[^)()]{0,15}\)','',r)
r=re.sub(r'\(שמות כט\)','',r)
r=re.sub(r"(^|\s)(גמ'|U)(?=\s)",' ',r)
m=open(mine,encoding='utf-8').read().split('\n')
mm=[]
for l in m:
    if l.startswith(('@','#','%')): continue
    l=re.sub(r'<<.*?>>','',l)
    l=re.sub(r'\^\^.*$','',l)
    l=re.sub(r'\{[^}]*\}','',l)
    l=re.sub(r'\[\[[^|]*\|([^\]]*)\]\]',r'\1',l)
    l=l.replace('**','')
    mm.append(l)
a,b=toks(r),toks(' '.join(mm))
# optional range on raw tokens
if len(sys.argv)>4: a=a[int(sys.argv[3]):int(sys.argv[4])]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,'RAW:',' '.join(a[max(0,i1-2):i2+2]),'| MINE:',' '.join(b[max(0,j1-2):j2+2]))
print('tokens',len(a),len(b))
