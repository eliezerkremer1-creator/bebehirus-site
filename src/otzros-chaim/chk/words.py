# תיבות יחידאיות שאינן בעץ חיים, בזוהר ובשאר הספר; כפילויות; מספר שאינו מתאים לשם
import re,collections,glob
SH='haigulim tanta akudim nekidim nekudim brudim atik arich aba zeir rapach anach leida muchin tzelem iburim melachim partzufim nukva yaakov rachel hearot onaah'.split()
import os
W=lambda t:re.findall(r'[א-ת"\']+',re.sub('[\u0591-\u05c7]','',t.replace('״','"').replace('׳',"'")))
ec=collections.Counter(W(re.sub('<[^>]+>',' ',open('/tmp/etzchaim.txt',encoding='utf8').read())))
T={}
for s in SH:
    for k,f in((s,f'{s}/inyan.txt'),(s+'*',f'eifa/{s}.txt')):
        if os.path.exists(f): T[k]=re.sub(r'@@L@@.*?@@|@@\w+@@','',open(f,encoding='utf8').read())
T['hakdama']=open('hakdama/inyan.txt',encoding='utf8').read(); T['od']=open('od-hakdama/inyan.txt',encoding='utf8').read()
own=collections.Counter(w for t in T.values() for w in W(t))
cc=collections.Counter()
for f in glob.glob('/tmp/corp/*'): cc.update(W(re.sub('<[^>]+>',' ',open(f,encoding='utf8',errors='ignore').read())))
print(len(cc),sum(cc.values()))
known=set(ec)|{w for w,c in cc.items() if c>=2}
def ok(w):
    if w in known: return True
    x=w
    for _ in range(3):
        if len(x)>3 and x[0] in 'והבכלמשד':
            x=x[1:]
            if x in known: return True
    return False
def ctx(t,w):
    m=re.search(r'(?<![א-ת"])'+re.escape(w)+r'(?![א-ת"])',t); return re.sub(r'\s+',' ',t[max(0,m.start()-35):m.end()+30]) if m else ''
n=0
print('## unknown')
for k,t in T.items():
    for w in dict.fromkeys(W(t)):
        if '"' in w or "'" in w or len(w)<3 or own[w]>1 or ok(w): continue
        n+=1; print(f'{k}|{w}| {ctx(t,w)}')
print(n)
print('## dup')
for k,t in T.items():
    w=re.sub(r'\s+',' ',t)
    for m in re.finditer(r'(?<![א-ת"])([א-ת"]{2,}) \1(?![א-ת"])',w): print(k,'|',w[max(0,m.start()-30):m.end()+25])
