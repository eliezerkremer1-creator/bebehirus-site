import re,difflib
t=open('rif2.txt').read()
lines=[]
for l in t.split('\n'):
    if l.startswith('@') or l.startswith('%'): continue
    if l.startswith('#'): l=l[1:]
    lines.append(l)
r='\n'.join(lines)
r=re.sub(r'<<.*?>>','',r); r=re.sub(r'\^\^.*','',r); r=re.sub(r'\{[^}]*\}','',r)
r=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',r)
r=r.replace('**','')
for h in ['משנה:','גמרא:']: r=r.replace(h,'')
def norm(w):
    w=re.sub(r'[^א-ת"\']','',w); w=w.strip('"').strip()
    return w
rw=[norm(w) for w in r.split() if norm(w)]
o=open('clean.txt').read()
o=o.split('\n',1)[1]  # drop hadran meimasai
o=re.sub(r'<h2>.*?</h2>','',o); o=re.sub(r'<[^>]+>','',o)
o=re.sub(r'\((דף|מכילתין|סוטה|שבת|שם|זבחים|פסחים|מו"ק|דברים|ישעיהו|תהילים|ירמיה|בראשית|עמוס|ויקרא)[^)]*\)','',o)
ow=[norm(w) for w in o.split() if norm(w)]
ow=[w for w in ow]
sm=difflib.SequenceMatcher(None,ow,rw,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal': print(tag,'OTZ:',ow[i1:i2],'MINE:',rw[j1:j2],'| ctx',' '.join(ow[max(0,i1-3):i1]))
