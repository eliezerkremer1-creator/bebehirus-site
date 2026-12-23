import re,difflib
raw=open('raw.txt').read().split('\n')
# perek: from line after 'הדרן עלך כיצד מברכין' to before 'הדרן עלך שלשה שאכלו'
i=[k for k,l in enumerate(raw) if 'הדרן עלך כיצד' in l][0]; j=[k for k,l in enumerate(raw) if 'הדרן עלך שלשה' in l][0]
r=' '.join(l for l in raw[i+1:j] if not l.startswith('<h2'))
r=re.sub(r'<[^>]+>','',r)
r=re.sub(r"(גמ'|מתני')",' ',r)
r=re.sub(r'\((דף|סנהדרין|גיטין|תהילים|משלי|ויקרא|דברים|עמוס)[^)]*\)',' ',r)
m=open('rif7.txt').read()
m=re.sub(r'<<.+?>>','',m)
m=re.sub(r'\^\^.*','',m)
m=re.sub(r'^[%@#].*$','',m,flags=re.M)
m=re.sub(r'\{[^}]*\}','',m)
m=re.sub(r'\[\[[^|]+\|(.+?)\]\]',r'\1',m)
def norm(s):
    s=s.replace('**','')
    s=re.sub(r'[\"\'״׳]','',s)
    s=re.sub(r'[^א-ת()\s]',' ',s)
    return s.split()
a,b=norm(r),norm(m)
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,'OTZ:',' '.join(a[i1:i2]),'| MINE:',' '.join(b[j1:j2]),'  @',' '.join(a[max(0,i1-3):i1]))
print(len(a),len(b))
