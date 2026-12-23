import re,sys,difflib,html
def strip(t):
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>',' ',t); return html.unescape(t)
def norm(t):
    t=re.sub(r'[֑-ׇ]','',t)
    t=re.sub(r'\[[^\]]*\]|\([^)]*\)|\{[^}]*\}',' ',t)   # drop bracketed refs
    t=re.sub(r'[״"\'׳,.;:?!–\-]',' ',t)
    return t.split()
def src_siman(fn,name,nxt):
    L=open(fn).read().split('\n')
    s=next(i for i,l in enumerate(L) if re.search(r'<h\d>[^<]*סימן '+name+'<',l))
    e=next(i for i,l in enumerate(L) if i>s and re.search(r'<h\d>[^<]*סימן '+nxt+'<',l))
    return strip('\n'.join(L[s+1:e]))
def mine(fn,which,simname=None):
    out=[];mode=None;cur=None
    for raw in open(fn).read().split('\n'):
        if raw.startswith('#SIMAN'): cur=raw[6:].strip(); continue
        if raw.startswith('#T '): cur=raw[3:].strip(); mode='tur'; continue
        if raw.startswith('#PAGE'): mode='tur'; continue
        if raw.startswith('#SA'): mode='sa'; sacur=None; continue
        if raw.startswith('#'): continue
        if mode=='sa' and raw.startswith('H '):
            m=re.match(r'H סימן (\S+)',raw); 
            if m: sacur=m.group(1)
            continue
        if mode=='tur' and which=='tur' and raw.startswith('L ') and (simname is None or cur==simname):
            out.append(raw[2:].split('@@')[0])
        if mode=='sa' and which=='sa' and raw[:2] in ('S ','L ','R ') :
            sc=sacur or cur
            if simname is None or sc==simname or (sacur is None and simname in PAGE_SIMS.get(fn,[])): out.append(raw[2:])
    return ' '.join(out)
PAGE_SIMS={}
def show(a,b,label):
    A=norm(a);B=norm(b)
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    print('=====',label,len(A),len(B))
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal': print(f'  {tag}: SRC[{" ".join(A[max(0,i1-2):i1])}] «{" ".join(A[i1:i2])}» -> «{" ".join(B[j1:j2])}»')
if __name__=='__main__':
    S='/home/claude/tur/yd/src/'
    hname={'תרע״א':'תרעא','תרע״ב':'תערב','תרע״ג':'תרעג','תרע״ד':'עדרת','תרע״ה':'תרעה','תרע״ו':'תרעו','תרע״ז':'תרעז','תרע״ח':'תרעח','תרע״ט':'תרעט','תר״פ':'תרפ','תרפ״א':'תרפא','תרפ״ב':'תרפב','תרפ״ג':'תרפג','תרפ״ד':'תרפד','תרפ״ה':'תרפה'}
    order=list(hname)
    files={'תרע״א':'671','תרע״ב':'672','תרע״ג':'673','תרע״ד':'674','תרע״ה':'675'}
    which=sys.argv[1]
    srcf=S+('טור.txt' if which=='tur' else 'שולחן ערוך, אורח חיים.txt')
    for i,n in enumerate(order[:-1]):
        f='/home/claude/tur/yd/data/'+files.get(n,'rest')+'.txt'
        try: src=src_siman(srcf,hname[n],hname[order[i+1]])
        except StopIteration:
            print('NOSRC',n); continue
        show(src,mine(f,which,n),n+' '+which)
