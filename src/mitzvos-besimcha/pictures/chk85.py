import re,glob
def norm(s):
    s=s.replace('־',' ')
    s=''.join(c for c in s if not ('֑'<=c<='ׇ'))
    s=re.sub(r'[^א-ת ]',' ',s)
    return ' '.join(s.split())
corpus={}
for f in glob.glob('c85/*.txt'): corpus[f]=norm(open(f,encoding='utf-8').read())
for f in glob.glob('chin/m/*.txt'): corpus[f]=norm(open(f,encoding='utf-8').read())
t=open('out/m_085_109.txt',encoding='utf-8').read()
t=re.sub(r'<[^>]+>','',t)
for line in t.split('\n'):
    line=re.sub(r'(?<=[\u05D0-\u05EA\u0591-\u05C7])"(?=[\u05D0-\u05EA])','\u05F4',line)
    for q in re.findall(r'"([^"]+)"',line):
        parts=[p for p in q.split('...') if norm(p)]
        for p in parts:
            n=norm(p)
            if len(n.split())<2: continue
            hit=[f for f,c in corpus.items() if n in c]
            if not hit: print('MISS:',n,'   <<',line[:40])
