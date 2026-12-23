import re,sys,difflib
def words(t,raw=False):
    t=re.sub(r'<<.*?>>','',t)
    t=re.sub(r'\^\^[^\n]*','',t)
    t=re.sub(r'^%.*$','',t,flags=re.M)
    t=re.sub(r'^@.*$','',t,flags=re.M)
    t=re.sub(r'^#(משנה|גמרא):','',t,flags=re.M)
    t=re.sub(r'^#הדרן עלך.*$','',t,flags=re.M)
    t=t.replace('<b>סליקו להו כירה</b>','').replace('<b>סליקו להו במה טומנין</b>','')
    t=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',t)
    t=re.sub(r'\((שמות[^)]*)\)','',t)
    t=re.sub(r'\{[^}]*\}','',t)
    t=t.replace('**','')
    t=re.sub(r'[^א-ת\'"\[\]() ]',' ',t)
    t=t.replace('(',' ').replace(')',' ')
    return [w.strip('"\'') if w.strip('"\'')!=w and len(w)<3 else w for w in t.split()]
a=words(open(sys.argv[1]).read()); b=words(open(sys.argv[2]).read())
# normalize trailing quote marks used as punctuation
def n(w): return re.sub(r'^["]|["]$','',w)
a=[n(w) for w in a]; b=[n(w) for w in b]
a=[w for w in a if w]; b=[w for w in b if w]
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op!='equal': print(op,' '.join(a[i1:i2]),'=>',' '.join(b[j1:j2]))
