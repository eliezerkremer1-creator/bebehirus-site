import re,sys,difflib,html
def strip(t):
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>',' ',t); return html.unescape(t)
def norm(t):
    t=re.sub(r'[֑-ׇ]','',t); t=re.sub(r'[\[\](){}]',' ',t); t=re.sub(r'[״"\'׳,.;:?!–\-…]',' ',t); return t.split()
def src(fn,k):
    L=open(fn).read().split('\n'); idx=[i for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]
    return strip('\n'.join(L[idx[k-1]+1:idx[k]]))
def mine(fn,which):
    out=[];mode='tur'
    for raw in open(fn).read().split('\n'):
        if raw.startswith('#SA'): mode='sa'; continue
        if raw.startswith('#'): continue
        if mode=='tur' and which=='tur' and raw.startswith('L '): out.append(raw[2:].split('@@')[0])
        if mode=='sa' and which=='sa' and raw[:2] in('S ','L ','R '): out.append(raw[2:])
    return ' '.join(out)
which=sys.argv[1]; d=sys.argv[2]; a,b=int(sys.argv[3]),int(sys.argv[4])
skip=sys.argv[5] if len(sys.argv)>5 else ''
S='/home/claude/tur/src/'+('טור.txt' if which=='tur' else 'שולחן ערוך, אורח חיים.txt')
for k in range(a,b+1):
    A=norm(src(S,k)); B=norm(mine(f'{d}/{k:02d}.txt',which))
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    print('=====',k,which,len(A),len(B))
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        line=f'  {tag}: [{" ".join(A[max(0,i1-2):i1])}] «{" ".join(A[i1:i2])}» -> «{" ".join(B[j1:j2])}»'
        if skip and re.search(skip,line): continue
        print(line[:200])
