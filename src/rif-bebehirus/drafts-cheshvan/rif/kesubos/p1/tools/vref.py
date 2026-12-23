# verify every ^^ Ein Mishpat ref: print the cited text (opening) so each one is opened and checked
import re,sys,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
CH={'או"ח':'אח','יו"ד':'יד','אה"ע':'אה','חו"מ':'חמ'}
def hn(t): return t.replace("'",'').replace('"','').replace('״','').replace('׳','')
RM=[os.path.basename(f)[6:-4] for f in glob.glob(S+'rmb_all/הלכות *.txt')]
def rmname(n):
    c=[x for x in RM if x==n] or [x for x in RM if x.startswith(n)]
    return c[0] if c else None
def seifs(rng):
    rng=hn(rng)
    if '-' in rng:
        a,b=rng.split('-'); 
        return [n2h(i) for i in range(h2n(a),h2n(b)+1)]
    return [rng]
import importlib
def sa_get(ch,s,se):
    d=sa_load(ch)
    if s not in d: return None
    return sa_seif(ch,s,se)
W=int(sys.argv[2]) if len(sys.argv)>2 else 160
err=0
for i,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    for m in re.finditer(r'\^\^([^<\n]+)',l):
        ref=m.group(1).strip()
        body=re.sub(r'<<.*?>>','',l[:m.start()])[-110:]
        print(f'\n### {i}: …{body}\n    [{ref}]')
        kind=None; ch=None; hil=None
        for part in ref.split(' · '):
            toks=part.split()
            if toks[0] in ('שו"ע','רמ"א'): kind='sa'; toks=toks[1:]
            elif toks[0]=='רמב"ם': kind='rm'; toks=toks[1:]
            if kind=='sa':
                if toks and toks[0] in CH: ch=CH[toks[0]]; toks=toks[1:]
                elif toks and toks[0]=='ורמ"א': toks=toks[1:]
                if toks and toks[0] in CH: ch=CH[toks[0]]; toks=toks[1:]
                items=' '.join(toks).split(', ')
                sim=None
                for it in items:
                    p=it.split()
                    if len(p)==2: sim=hn(p[0]); se=p[1]
                    else: se=p[0]
                    for x in seifs(se):
                        t=sa_get(ch,sim,x)
                        if t is None: print('    !! NOT FOUND SA',ch,sim,x); err+=1
                        else: print(f'    SA {ch} {sim}:{x} :: {t[:W]}')
            else:
                k=next((j for j,t in enumerate(toks) if ',' in t),None)
                if k is None: print('    !! BAD RM',part); err+=1; continue
                if k>0: hil=rmname(' '.join(toks[:k])); toks=toks[k:]
                for it in ' '.join(toks).split(', '):
                    p,h=it.split(',')
                    for x in seifs(h):
                        t=None
                        try: t=rm_hal(hil,p,x)
                        except Exception as e: pass
                        if t is None: print('    !! NOT FOUND RM',hil,p,x); err+=1
                        else: print(f'    RM {hil} {p},{x} :: {t[:W]}')
print('\nREF ERRORS',err)
