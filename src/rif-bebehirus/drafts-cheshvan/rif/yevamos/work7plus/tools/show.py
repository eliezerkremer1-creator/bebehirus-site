import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
V={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def num(h): return sum(V.get(c,0) for c in h)
INV=sorted(V.items(),key=lambda x:-x[1])
def heb(n):
    o=''
    for c,v in INV:
        while n>=v:
            o+=c; n-=v
    return o.replace('יה','טו').replace('יו','טז')
RMF=[f[6:-4] for f in os.listdir(S+'rmb_all') if f.startswith('הלכות')]
def rmname(n):
    c=[f for f in RMF if f==n] or [f for f in RMF if f.startswith(n)]
    return c[0] if c else None
CH={'אה"ע':'אה','יו"ד':'יד','חו"מ':'חמ','או"ח':'אח'}
W=int(os.environ.get('W','260'))
def rng(s):
    out=[]
    for part in s.split(','):
        part=part.strip().replace("'",'').replace('"','')
        if '-' in part:
            a,b=part.split('-'); out+=list(range(num(a),num(b)+1))
        elif part: out.append(num(part))
    return out
def show(spec):
    for grp in spec.split('·'):
        grp=grp.strip()
        m=re.match(r'שו"ע(?: ורמ"א)? (\S+) (.*)',grp)
        if m:
            ch=CH[m.group(1)]; rest=m.group(2)
            # tokens: siman seif[-seif], seif ...  e.g. קע"ב א', ג'  or ה' ב', ז'-ח'
            toks=[t.strip() for t in re.split(r',\s*',rest)]
            sim=None
            for t in toks:
                p=t.split()
                if len(p)==2: sim=p[0]; t=p[1]
                s=heb(num(sim.replace('"','').replace("'",'')))
                for k in rng(t):
                    print(f'  SA {ch} {s}:{heb(k)} ::', (sa_seif(ch,s,heb(k)) or 'NONE')[:W])
            continue
        m=re.match(r'(?:רמב"ם )?(.+?) (\S+,.*)$',grp)
        if m:
            h=rmname(m.group(1).strip())
            parts=re.findall(r'(\S+?),(\S+?)(?=,\s*\S+,|$|, )',m.group(2).replace(' ',''))
            # simpler: split by ', ' sequences of perek,halacha
            items=re.split(r',\s+',m.group(2))
            per=None
            for it in items:
                if ',' in it:
                    per,hl=it.split(',',1)
                else: hl=it
                for hh in hl.split(','):
                    for k in rng(hh):
                        print(f'  RM {h} {per}:{heb(k)} ::',(rm_hal(h,heb(num(per)),heb(k)) if h else 'NO HILCHOS') if True else '', sep=' ')
            continue
        print('  ?? ',grp)
if __name__=='__main__':
    for l in open(sys.argv[1],encoding='utf-8'):
        if '^^' in l:
            txt=re.sub(r'<<.*?>>','',l.split('^^')[0])[-90:]
            print(txt.strip()); show(l.split('^^')[1].strip())
