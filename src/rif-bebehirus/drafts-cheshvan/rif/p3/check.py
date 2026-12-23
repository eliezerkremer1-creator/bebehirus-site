import re,difflib
def norm(s):
    s=s.replace('״','"').replace('׳',"'")
    s=re.sub(r'[֑-ׇ]','',s)
    s=re.sub(r'[^א-ת"\' \n]',' ',s)
    return [w.strip("'\"") if w in ('"',"'") else w for w in s.split() if w.strip('"\'')]
oz=open('perek.txt').read()
oz=re.sub(r'<h2>.*?</h2>',' ',oz); oz=re.sub(r'<[^>]+>','',oz)
oz=re.sub(r'\((?:[^()]*?(?:דף|שם|לעיל)[^()]*?|[^()]*?[׳״][^()]*?:[^()]*?|משלי יט|תהלים קכה|שמות כ|דברים ה|שופטים ו|דברים ז)\)',' ',oz)
r=open('rif3.txt').read()
r=re.sub(r'<<.*?>>','',r); r=re.sub(r'\^\^.*','',r); r=re.sub(r'(?m)^%.*$','',r); r=re.sub(r'(?m)^[@#].*$','',r)
r=re.sub(r'\{.*?\}','',r); r=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',r); r=r.replace('**','')
a=[w.replace('"','').replace("'",'') for w in norm(oz)]; b=[w.replace('"','').replace("'",'') for w in norm(r)]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,' '.join(a[max(0,i1-3):i1]),'[',' '.join(a[i1:i2]),'] -> [',' '.join(b[j1:j2]),']')
