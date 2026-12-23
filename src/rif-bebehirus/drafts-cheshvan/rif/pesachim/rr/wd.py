import re,sys,difflib
def mine(path):
    out=[]
    for l in open(path,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l or l[0] in '@#%&': continue
        l=re.sub(r'<<[^>]*>>','',l)
        l=re.sub(r'\^\^.*$','',l)
        l=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',l)
        l=re.sub(r'\{[^}]*\}','',l)
        out.append(l)
    return norm(' '.join(out))
def raw(path):
    t=open(path,encoding='utf-8').read()
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<sup[^>]*>.*?</sup>','',t)
    t=re.sub(r'<h2>[^<]*</h2>','',t); t=re.sub(r'@@[^\n]*','',t)
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'\[\[B:([^\]]*)\]\]',r'\1',t)
    t=re.sub(r'^U ','',t,flags=re.M)
    t=re.sub(r'\((?:דף|ד\'|שם|ברכות|במכילתין|מכלתין|ע"ז|יבמות|סנהדרין|מנחות|חולין|ב"ב|ערלה|כתובות|מו"ק|ר"ה|בכורות)[^)]*\)','',t)
    return norm(t)
def norm(s):
    s=s.replace('**','')
    s=re.sub(r'[^א-ת"\' ]',' ',s)
    s=s.replace('״','"')
    return [w.strip("'\"") or w for w in s.split()]
if __name__=="__main__":
  a=raw(sys.argv[1]); b=mine(sys.argv[2])
  sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
  for op,i1,i2,j1,j2 in sm.get_opcodes():
      if op!='equal':
          print(op,'RAW:',' '.join(a[max(0,i1-3):i2+3]),' || MINE:',' '.join(b[max(0,j1-3):j2+3]))
