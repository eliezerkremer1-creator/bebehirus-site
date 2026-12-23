import re,sys,difflib
sys.path.insert(0,'/home/claude/rif/shabbos/p13/work')
from ext import lines
# usage: align.py rifN.txt firstpage lastpage [skip_before_word] 
NIK=re.compile('[֑-ׇ]')
def nw(w):
    w=NIK.sub('',w)
    w=re.sub(r'[\'"׳״`’‘“”,.:;!?()\[\]{}|=\-–—>< ‏*^%&_+~\\/]','',w)
    return w
def ours(path):
    out=[]
    for i,l in enumerate(open(path,encoding='utf-8')):
        l=l.rstrip('\n')
        if not l or l[0] in '@#%': continue
        l=re.sub(r'<<.*?>>','',l); l=re.sub(r'\^\^.*$','',l)
        l=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',l)
        l=re.sub(r'\{[^}]*\}','',l); l=l.replace('**','')
        for w in l.split():
            n=nw(w)
            if n: out.append((n,i+1,w))
    return out
def ocr(a,b,H=30,C=45):
    out=[]
    for p in range(a,b+1):
        ls=[l for l in lines(p) if l['y0']>230 and l['h']>=H and l['conf']>=C and ((l['x1']-l['x0'])>=500 or l['h']>=40)]
        good=[l for l in ls if l['conf']>=75 and l['h']>=36 and (l['x1']-l['x0'])>=500]
        if good:
            xs0=sorted(l['x0'] for l in good)[len(good)//2]; xs1=sorted(l['x1'] for l in good)[len(good)//2]
            def inr(l):
                ov=max(0,min(l['x1'],xs1+50)-max(l['x0'],xs0-50))
                return ov>=0.8*(l['x1']-l['x0'])
            ls=[l for l in ls if inr(l) or (l['conf']>=60 and l['h']>=35 and (l['x1']-l['x0'])>=0.6*(xs1-xs0))]
        ls.sort(key=lambda l:l['y0'])
        for l in ls:
            txt=re.sub(r'\([^()]{0,40}\)','',' '.join(l['words']))
            for w in re.sub(r'([,.:;])(?=\S)',r'\1 ',txt).split():
                n=nw(w)
                if n: out.append((n,p,l['y0'],w))
    return out
PH=[(('תנו','רבנן'),'תר'),(('מערב','שבת'),'מעש'),(('אמר','ליה'),'אל'),(('אמר','להו'),'אלהו'),(('אמר','רבי'),'אר'),(('אמר','ר'),'אר'),
(('בית','שמאי'),'בש'),(('בית','הלל'),'בה'),(('בית','שמאי','אומרים'),'בש'),(('על','גבי'),'עג'),(('בין','השמשות'),'ביהש'),(('הני','מילי'),'המ'),
(('קיימא','לן'),'קיל'),(('תלמוד','לומר'),'תל'),(('יום','טוב'),'יוט'),(('יום','הכפורים'),'יוהכ'),(('רשות','הרבים'),'רהר'),(('ואי','בעית','אימא'),'ואבעא'),(('איבעית','אימא'),'איבעא'),
(('ר','אליעזר'),'רא'),(('ר','אלעזר'),'רא'),(('ר','שמעון'),'רש'),(('ר','עקיבא'),'רע'),(('ר','יהודה'),'רי'),(('ר','מאיר'),'רמ'),(('ר','יוחנן'),'רי'),(('ר','יוסי'),'רי'),(('ר','ישמעאל'),'רי'),
(('אמר','רב'),'אמררב'),(('שנאמר',),'שנא'),(('אומרים',),'אומ')]
SING={'רבי':'ר','אפילו':'אפי','איתמר':'אתמר','דתניא':'דתני','תניא':'תני','ליה':'לי','מתניתין':'מתני','כוותיה':'כוותי','בגמרא':'בגמ'}
def canon(L):
    out=[];i=0
    while i<len(L):
        w=SING.get(L[i][0],L[i][0])
        hit=None
        for ph,rep in sorted(PH,key=lambda x:-len(x[0])):
            n=len(ph); ws=[SING.get(x[0],x[0]) for x in L[i:i+n]]
            if tuple(ws)==tuple(SING.get(p,p) for p in ph): hit=(n,rep);break
        if hit:
            n,rep=hit; out.append((rep,)+L[i][1:-1]+(' '.join(x[-1] for x in L[i:i+n]),)); i+=n
        else:
            out.append((w,)+L[i][1:]); i+=1
    return out
if __name__=='__main__':
    A=canon(ours(sys.argv[1])); B=canon(ocr(int(sys.argv[2]),int(sys.argv[3])))
    a=[x[0] for x in A]; b=[x[0] for x in B]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    eq=0
    FL=[]
    CONF=str.maketrans('טגחדםזךןץפ','מנהרסוכנצס')
    def same(x,y): return x.translate(CONF)==y.translate(CONF)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': eq+=i2-i1; continue
        if op=='replace' and i2-i1==j2-j1 and all(same(a[i1+k],b[j1+k]) for k in range(i2-i1)): continue
        if op=='replace' and same(''.join(a[i1:i2]),''.join(b[j1:j2])): continue
        if op=='replace' and i2-i1==j2-j1 and all(same(a[i1+k],b[j1+k]) or (min(len(a[i1+k]),len(b[j1+k]))>=2 and (a[i1+k].startswith(b[j1+k]) and "'" in B[j1+k][-1] or b[j1+k].startswith(a[i1+k]) and ("'" in A[i1+k][-1] or '"' in A[i1+k][-1]))) for k in range(i2-i1)): continue
        if op=='insert' and all(re.fullmatch(r'גמ|מתני',b[k]) for k in range(j1,j2)): continue
        if op=='insert' and j2-j1>60: print('BIGINSERT',B[j1][1:3],B[j2-1][1:3]); continue
        ln=A[i1][1] if i1<len(A) else A[-1][1]
        pg=B[j1][1:3] if j1<len(B) else B[-1][1:3]
        FL.append((pg[0],pg[1]))
        print(f"{len(FL):3} {op:7} L{ln} p{pg[0]}y{pg[1]} | {' '.join(x[2] for x in A[i1:i2])} ==> {' '.join(x[3] for x in B[j1:j2])}   [ctx: {' '.join(x[2] for x in A[max(0,i1-3):i1])}]")
    print('equal words',eq,'of',len(a),len(b),file=sys.stderr)
    import json; json.dump(FL,open(sys.argv[4] if len(sys.argv)>4 else 'flags.json','w'))
