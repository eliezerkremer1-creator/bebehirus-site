# השוואה לעדים מקבילים (עץ חיים, שער ההקדמות, מבוא שערים): חילופי תיבה אחת בתוך רצף שוה
import re,collections,json,os,sys
sys.path.insert(0,'chk')
L=json.load(open('chk/split.json',encoding='utf8')); nn=lambda s:re.sub(r'[.,:;()\[\]?!]','',s)
g=collections.defaultdict(collections.Counter)
for k,a,b,*_ in L: g[nn(a)][nn(b)]+=1
D={a:c.most_common(1)[0][0].split() for a,c in g.items() if ('"' in a or "'" in a) and c.most_common(1)[0][0]}
def toks(t):
    t=re.sub(r'<[^>]+>|@@L@@.*?@@|@@\w+@@|\([^()]{0,40}\)','',t); t=re.sub('[\u0591-\u05c7]','',t).replace('״','"').replace('׳',"'").replace('־',' ')
    r=[]
    for w in re.findall(r"[א-ת][א-ת\"']*",t): r+=D.get(w,[w])
    return r
W=[('ע"ח',toks(open('/tmp/etzchaim.txt',encoding='utf8').read())),('שהק',toks(open('/tmp/corp/005-שער ההקדמות.txt',encoding='utf8').read())),('מבו"ש',toks(open('/tmp/corp/001-מבוא שערים.txt',encoding='utf8').read()))]
SH='haigulim tanta akudim nekudim brudim atik arich aba zeir rapach anach leida muchin tzelem iburim melachim partzufim nukva yaakov rachel hearot onaah'.split()
K=3
idx=[]
for n,w in W:
    d=collections.defaultdict(list)
    for i in range(len(w)-K): d[tuple(w[i:i+K])].append(i)
    idx.append(d)
def sm(x): return re.sub('[וי]','',x).translate(str.maketrans('ךםןףץ','כמנפצ')).rstrip('נמ')
triv=lambda a,b: sm(a)==sm(b) or a.lstrip('וד')==b.lstrip('וד') or a.lstrip('שד')==b.lstrip('שד') or a.replace('עילא','עלא')==b.replace('עילא','עלא') or a.replace('אימא','אמא')==b.replace('אימא','אמא') or a.replace('"','')==b.replace('"','')
def run(tag,T):
    seen=collections.defaultdict(dict); same=collections.Counter()
    for i in range(K,len(T)-1-K):
        pre=tuple(T[i-K:i]); 
        for (n,w),d in zip(W,idx):
            for j in d.get(pre,())[:400]:
                if w[j+K]==T[i]:
                    if w[j+K+1:j+2*K]==T[i+1:i+K]: same[i]+=1
                    continue
                if w[j+K+1:j+K+1+K]==T[i+1:i+1+K]:  # החלפה
                    # הקשר רחב: לפחות 8 תיבות שוות סביב
                    e=sum(1 for q in range(1,8) if j+K-q>=0 and i-q>=0 and w[j+K-q]==T[i-q])+sum(1 for q in range(1,8) if i+q<len(T) and j+K+q<len(w) and w[j+K+q]==T[i+q])
                    if e>=9: seen[i][(n,w[j+K])]=1
    o=[]
    for i,v in seen.items():
        if same[i]: continue
        alt={b for _,b in v}
        if all(triv(T[i],b) for b in alt): continue
        o.append(f"{tag}| {' '.join(T[max(0,i-7):i])} «{T[i]}» {' '.join(T[i+1:i+7])}  ← "+', '.join(f'{b} ({n})' for n,b in v))
    return o
A=[]
for s in SH:
    for k,f in((s,f'{s}/inyan.txt'),(s+'*',f'eifa/{s}.txt')):
        if os.path.exists(f):
            r=run(k,toks(open(f,encoding='utf8').read())); print(k,len(r),file=sys.stderr); A+=r
print('\n'.join(A))
