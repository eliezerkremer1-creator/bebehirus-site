import pickle,re
T=pickle.load(open('tn.pkl','rb'))
s=open('/home/claude/sh/src.txt').read()
def noT(x): return re.sub(r'[\u0591-\u05AF\u05BD\u05C0\u05C3]','',x).replace('\u05BE',' ').replace('־',' ')
def cons(x):
    x=x.replace('ה׳','יהוה').replace(',','')
    return re.sub(r'\s+',' ',re.sub(r'[\u05B0-\u05C7]','',noT(x))).strip()
import unicodedata
def nk(x): return unicodedata.normalize('NFD',re.sub(r'\s+',' ',noT(x)).replace('ה׳','יְהוָה').replace(',','')).strip()
# 1. pasuk text of the perek vs Tanach
cur=None;acc={};PER='א'
for l in s.split('\n'):
    if l.startswith('#C|'): PER={'2':'ב','3':'ג','4':'ד','5':'ה','6':'ו'}[l.split('|')[1]]
    elif l.startswith('@'): cur=(PER,l.split('|')[1]);acc[cur]=''
    elif l.startswith('B:'): acc[cur]+=l[2:]+' '
for k,v in acc.items():
    a=re.sub(r'\s+','',v).replace('־','־'); b=re.sub(r'\s+','',T[('שמות',k[0],k[1])])
    a2=re.sub(r'[\u05BD]','',a); b2=re.sub(r'[\u05BD]','',b)
    pass
# 2. quoted pesukim with nikud + reference
pat=re.compile(r'"([^"]*[\u05B0-\u05BC][^"]*)"\s*\(([^)]*)\)')
for m in pat.finditer(s):
    q,ref=m.group(1),m.group(2)
    r=re.match(r'(?:(להלן|לעיל|שם|פסוק)\s*)?(.*?)\s*([א-ת]+), ([א-ת]+)$',ref)
    book=per=pas=None
    if ref=='שם': print('SHEM',q[:30]);continue
    m2=re.match(r'פסוק ([א-ת]+)$',ref)
    if m2: book,per,pas='שמות','א',m2.group(1)
    else:
        m3=re.match(r'(להלן |לעיל )?(.*?)\s?([א-ת]+), ([א-ת]+)$',ref)
        if not m3: print('REF?',ref,q[:30]);continue
        book=m3.group(2) or 'שמות'; per,pas=m3.group(3),m3.group(4)
        book={'ירמיה':'ירמיהו','ישעיה':'ישעיהו'}.get(book,book)
    v=T.get((book,per,pas))
    if v is None: print('NOVERSE',ref,q[:30]);continue
    parts=[p.strip(' ,') for p in q.split('...')]
    for p in parts:
        if cons(p) not in cons(v): print('CONS MISMATCH',ref,'\n  Q:',p,'\n  V:',nk(v))
        elif nk(p).replace(',','') not in nk(v):
            print('NIKUD DIFF',ref,'\n  Q:',nk(p),'\n  V:',nk(v))
print('done')
