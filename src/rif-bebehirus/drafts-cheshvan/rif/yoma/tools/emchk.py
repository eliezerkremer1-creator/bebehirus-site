# emchk.py rifN.txt : resolve every ^^ ref and print its text next to the Rif line
import re,sys,os,glob
sys.path.insert(0,'/home/claude/rif/yoma/tools')
from lib import sa,rm,SP
W=int(os.environ.get('W','160'))
HEB={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def num(s): return sum(HEB.get(c,0) for c in s)
def heb(n):
    out=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: out+=c; n-=v
    return out.replace('יה','טו').replace('יו','טז')
def clean(x): return re.sub(r'[\'"״׳]','',x)
CH={'יו"ד':'yd','אה"ע':'eh','חו"מ':'cm','או"ח':'oc'}
RMB=[os.path.basename(f)[6:-4] for f in glob.glob(SP+'rmb_all/הלכות *.txt')]
AL={'תפלה':'תפילה וברכת כהנים','תפילה':'תפילה וברכת כהנים','עבודת יוה"כ':'עבודת יום הכפורים','שופר':'שופר וסוכה ולולב','סוכה':'שופר וסוכה ולולב','לולב':'שופר וסוכה ולולב','יו"ט':'שביתת יום טוב','ק"ש':'קריאת שמע','תפילין':'תפילין ומזוזה וספר תורה','ע"ז':'עבודה זרה וחוקות הגויים','חנוכה':'מגילה וחנוכה','שמיטה':'שמיטה ויובל','סנהדרין':'סנהדרין והעונשין המסורין להם'}
def rmbfile(name):
    name=AL.get(name,name)
    for f in RMB:
        if f==name: return f
    c=[f for f in RMB if f.startswith(name)]
    return c[0] if c else None
def expand(spec):
    # 'ג,ד-ה' / 'ב,י-יא' / 'ה,ב,ו-ז' / 'ד,א-ב, ה,יט'
    res=[]; perek=None
    for grp in [g.strip() for g in spec.split(', ')]:
        parts=grp.split(',')
        if len(parts)>=2: perek=parts[0]; hs=parts[1:]
        else: hs=parts
        for p in hs:
            if '-' in p:
                a,b=p.split('-'); res+=[(perek,heb(i)) for i in range(num(a),num(b)+1)]
            else: res.append((perek,clean(p)))
    return res
def resolve(ref):
    out=[]
    for seg in ref.split('·'):
        seg=seg.strip()
        if seg.startswith('שו"ע'):
            s=seg[4:].strip(); s=s.replace('ורמ"א','').strip(); ch='oc'
            for k,v in CH.items():
                if s.startswith(k): ch=v; s=s[len(k):].strip()
            cur=None
            for item in re.split(r',\s*',s):
                t=item.split()
                if len(t)==1 and cur: t=[cur,t[0]]
                if len(t)>=2: cur=t[0]
                if len(t)<2: out.append(('??',item)); continue
                sim=clean(t[0]); se=clean(t[1])
                ses=[se]
                if '-' in se:
                    a,b=se.split('-'); ses=[heb(i) for i in range(num(a),num(b)+1)]
                for x in ses:
                    out.append((f'SA {ch} {sim}:{x}', sa(ch).get((sim,x),'**NONE**')))
        elif seg.startswith('רמב"ם'):
            s=seg[5:].strip()
            # may contain multiple 'name p,h, name2 p,h'
            for sub in re.split(r',\s+(?=[א-ת"]{2,}\s)',s):
                m=re.match(r'(.+?)\s+([א-ת]+,.+)$',sub.strip())
                if not m: out.append(('??',sub)); continue
                f=rmbfile(m.group(1))
                if not f: out.append(('NOFILE',sub)); continue
                for k in expand(m.group(2)):
                    out.append((f'RM {f} {k[0]},{k[1]}', rm(f).get(k,'**NONE**')))
        else: out.append(('??',seg))
    return out
for i,ln in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    if '^^' not in ln: continue
    body,ref=ln.rstrip().split('^^',1)
    body=re.sub(r'<<.*?>>','',body); body=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',body)
    print(f'{i}: {body[-90:]}   ^^{ref}')
    for k,t in resolve(ref): print('     ',k,'::',t[:W])
