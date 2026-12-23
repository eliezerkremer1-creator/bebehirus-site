import re,sys
M={'א':'אחד','ב':'שני','ג':'שלשה','ד':'ארבעה','ה':'חמשה','ו':'ששה','ז':'שבעה','ח':'שמונה','ט':'תשעה','י':'עשרה','יא':'אחד עשר','יב':'שנים עשר','יג':'שלשה עשר','יד':'ארבעה עשר','טו':'חמשה עשר','טז':'ששה עשר','יז':'שבעה עשר','יח':'שמונה עשר','יט':'תשעה עשר','כ':'עשרים'}
def num(h):
    if h in M: return M[h]
    tens={'כ':'עשרים','ל':'שלשים','מ':'ארבעים','נ':'חמשים'}
    return M[h[1]]+' ו'+tens[h[0]] if len(h)==2 and h[0] in tens else h
MASC={'א':'אחד','ב':'שנים','ג':'שלשה','ד':'ארבעה','ה':'חמשה','ו':'ששה','ז':'שבעה','ח':'שמונה','ט':'תשעה','י':'עשרה'}
FEM={'א':'אחת','ב':'שתי','ג':'שלש','ד':'ארבע','ה':'חמש','ו':'שש','ז':'שבע','ח':'שמונה','ט':'תשע','י':'עשר'}
import collections
_V=None
def trunc(t):
    global _V
    if _V is None:
        txt=open('/home/claude/tur/eh/src/שולחן ערוך, אורח חיים.txt').read()+open('/home/claude/tur/eh/src/טור.txt').read()
        _V=collections.Counter(re.findall(r'[א-ת]+',re.sub(r'<[^>]+>',' ',txt)))
    def f(m):
        w=m.group(1)
        if len(w)<3: return m.group(0)
        c=[(w+x if x not in 'םןץףך' or True else w+x) for x in 'םאהןתיךו']
        best=max(c,key=lambda z:_V.get(z,0))
        if _V.get(best,0)<3: return m.group(0)
        if w in ('מהל','הל','סי','פ','ס'): return m.group(0)
        return best
    return re.sub(r'(?<![א-ת])([א-ת]+)׳(?![א-ת])',f,t)
def rshut(t):
    t=re.sub(r'(?<![א-ת])([ובלמכדשה]{0,3})ר״ה(?![א-ת])',lambda m:m[1]+'רשות הרבים',t)
    t=re.sub(r'(?<![א-ת])([ובלמכדשה]{0,3})רה״י(?![א-ת])',lambda m:m[1]+'רשות היחיד',t)
    t=re.sub(r'(?<![א-ת])([ובלמכדשה]{0,3})רה״ר(?![א-ת])',lambda m:m[1]+'רשות הרבים',t)
    return t
def nums(t):
    t=re.sub(r'(?<![א-ת])([א-י])׳ על ([א-י])׳',lambda m:MASC[m[1]]+' על '+MASC[m[2]],t)
    t=re.sub(r'(?<![א-ת])([א-י])׳(?= (?:טפחים|ימים|פעמים|חדשים|שנים|ברכות|כוסות|זיתים|מילין|רבוא|ספרים|גברי))',lambda m:MASC[m[1]],t)
    t=re.sub(r'(?<![א-ת])([א-י])׳(?= (?:אמות|אמה|שעות|פרשיות|תעניות|ביצים|מאות|אצבעות|פעמים))',lambda m:FEM[m[1]],t)
    t=re.sub(r'(?<![א-ת])(גבוה|גבוהה|גבוהים|גבוהות|עמוק|עמוקה|עמוקים|רחב|רחבה|רחבים|תוך|בתוך|בולט|בולטת|ברוחב|בגובה|עובי) ([א-י])׳(?![א-ת])',lambda m:m[1]+' '+MASC[m[2]],t)
    t=re.sub(r'(?<![א-ת])(?<!סעיף )(?<!סימן )(?<!פרק )(?<!הלכה )(?<!דף )א׳(?= [א-ת])','אחד',t)
    t=trunc(t)
    t=re.sub(r'(?<![א-ת])([מל])([גדי])׳(?![א-ת])',lambda m:m[1]+MASC[m[2]],t)
    return t
if __name__=='__main__' and sys.argv[1]=='fix':
    for f in sys.argv[2:]:
        x=open(f).read(); y=nums(x)
        pass
        if y.strip(): open(f,'w').write(y)
    sys.exit()
s=int(sys.argv[1]); T='/home/claude/tur/eh/tmp/'
raw=open(f'{T}s{s}.txt').read().split('\n')
def header(h):
    h=h.strip().rstrip(':').strip()
    q=lambda x:x.replace('"','״').replace("'",'׳')
    m=re.match(r'^(.*?)(?:^|[\s.,]+)ו?ובו\s+(.*)$',h)
    if not m: return q(h)
    title,rest=m.group(1).strip().rstrip('.').strip(),m.group(2).strip()
    r=re.sub(r'["\'׳״]','',rest)
    mm=re.match(r'^([א-ת]{1,2})\s*ס(עיפים|עיפי|עיף)?$',r) or re.match(r'^ס([א-ת]{1,2})$',r)
    if r in ('סא','סעיף א','סעיף אחד','א סעיף','אס'): n='א'
    elif mm: n=mm.group(1)
    else: return q(h)
    t=trunc(q(title))
    return (t+', ' if t else '')+('ובו סעיף אחד' if n=='א' else f'ובו {num(n)} סעיפים')
hd=header(raw[1])
if hd.startswith(', '): hd=hd[2:]
body=nums(open(f'{T}sa{s}.dsl').read())
pass  # rshut disabled for EH/CM
print('#SA\nH '+hd+'\n'+body.rstrip()+'\n')
