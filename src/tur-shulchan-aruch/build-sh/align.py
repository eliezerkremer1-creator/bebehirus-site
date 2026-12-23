import re,glob,difflib,collections,pickle,os
G={c:v for c,v in zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400])}
gem=lambda s:sum(G.get(c,0) for c in s)
def norm(w): return re.sub(r'[^\u05d0-\u05ea"\'״׳]','',w).replace('״','"').replace('׳',"'")
def load(fn):
    L=open(fn,encoding='utf8').read().split('\n'); d={}
    idx=[i for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]+[len(L)]
    for a,b in zip(idx,idx[1:]):
        n=gem(re.sub(r'<[^>]+>','',L[a]).replace('סימן','')); t='\n'.join(L[a+1:b])
        t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>',' ',t); d.setdefault(n,t)
    return d
parts={'oc':('src/שולחן ערוך, אורח חיים.txt',[l.strip() for i in range(1,11) for l in open(f'tmp/src_{i}.txt')]),
 'yd':('src/שולחן ערוך, יורה דעה.txt',sorted(glob.glob('yd/data/*.txt'))),
 'eh':('src/שולחן ערוך, אבן העזר.txt',sorted(glob.glob('eh/data/*.txt'))),
 'cm':('src/שולחן ערוך, חושן משפט.txt',sorted(glob.glob('cm/data/*.txt')))}
pairs=collections.defaultdict(list); other=[]
for p,(src,files) in parts.items():
    S=load(src)
    for f in files:
        if not os.path.exists(f): continue
        txt=open(f,encoding='utf8').read().split('\n')
        # split into siman chunks by #T
        cur=None; insa=False; blocks=collections.defaultdict(list)
        for n,l in enumerate(txt,1):
            if l.startswith('#T '): cur=gem(l[3:]); insa=False
            elif l.startswith('#SA'): insa=True
            elif l.startswith('#'): pass
            elif insa and l[:2] in('S ','L ','R '): 
                t=l[2:]
                if l[0]=='S': t=re.sub(r'^\([א-ת]+\)\s*(\[[א-ת]+\])?','',t)
                for w in t.split():
                    w2=norm(w)
                    if w2: blocks[cur].append((w2,n))
        for sm_,ws in blocks.items():
            if sm_ not in S: other.append((f,sm_,'nosrc')); continue
            a=[x for x in (norm(w) for w in re.sub(r'\([א-ת]{1,3}\)',' ',S[sm_]).split()) if x]
            b=[w for w,_ in ws]
            m=difflib.SequenceMatcher(None,a,b,autojunk=False)
            for tag,i1,i2,j1,j2 in m.get_opcodes():
                if tag=='equal': continue
                s=' '.join(a[i1:i2]); d=' '.join(b[j1:j2]); ln=ws[min(j1,len(ws)-1)][1]
                ctx=' '.join(a[max(0,i1-4):i1])+' ['+s+'] '+' '.join(a[i2:i2+4])
                if tag=='replace' and i2-i1<=3 and j2-j1<=7 and ('"' in s or "'" in s):
                    pairs[(s,d)].append((f,ln,ctx))
                else: other.append((f,ln,tag,s[:80],d[:80]))
pickle.dump((dict(pairs),other),open('/tmp/al/out.pkl','wb'))
print(len(pairs),sum(len(v) for v in pairs.values()),len(other))
