import re, sys, os, glob
sys.path.insert(0, '/home/claude/rif/beitza/tools')
from lib import sa, rm
SP = '/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
HEB = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def num(s): return sum(HEB.get(c, 0) for c in s)
def heb(n):
    out = ''
    for v, c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק')]:
        while n >= v: out += c; n -= v
    if n == 15: return out + 'טו'
    if n == 16: return out + 'טז'
    for v, c in [(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n >= v: out += c; n -= v
    return out
def k(s): return re.sub(r'[\'"״׳]', '', s).strip()
def rng(s):
    s = s.strip()
    if '-' in s:
        a, b = s.split('-')
        return [heb(i) for i in range(num(k(a)), num(k(b)) + 1)]
    return [k(s)]
CH = {'יו"ד': 'yd', 'אה"ע': 'eh', 'חו"מ': 'cm', 'או"ח': 'oc'}
RMN = [os.path.basename(x)[6:-4] for x in glob.glob(SP + 'rmb_all/הלכות *.txt')]
ALIAS = {'יום טוב': 'שביתת יום טוב', 'ק"ש': 'קריאת שמע', 'תפלה': 'תפילה וברכת כהנים', 'תפילה': 'תפילה וברכת כהנים',
         'מגילה': 'מגילה וחנוכה', 'חנוכה': 'מגילה וחנוכה', 'תענית': 'תעניות', 'שופר': 'שופר וסוכה ולולב', 'סוכה': 'שופר וסוכה ולולב', 'לולב': 'שופר וסוכה ולולב',
         'ס"ת': 'תפילין ומזוזה וספר תורה', 'תפילין': 'תפילין ומזוזה וספר תורה', 'ספר תורה': 'תפילין ומזוזה וספר תורה', 'מזוזה': 'תפילין ומזוזה וספר תורה',
         'עשור': 'שביתת עשור', 'אבל': 'אבל', 'ת"ת': 'תלמוד תורה', 'תלמוד תורה': 'תלמוד תורה', 'נדרים':'נדרים', 'ע"ז':'עבודה זרה וחוקות הגויים','עבודה זרה':'עבודה זרה וחוקות הגויים',
         'כלי המקדש':'כלי המקדש והעובדין בו','סנהדרין':'סנהדרין והעונשין המסורין להם','מעשר שני':'מעשר שני ונטע רבעי','ביכורים':'ביכורים ושאר מתנות כהונה שבגבולין','רוצח':'רוצח ושמירת נפש','מלכים':'מלכים ומלחמות','תמידין':'תמידים ומוספין','תמידים':'תמידים ומוספין','מתנות עניים':'מתנות עניים','קידוש החודש':'קידוש החודש','ממרים':'ממרים','שבת':'שבת','עירובין':'עירובין','חמץ ומצה':'חמץ ומצה','שחיטה':'שחיטה','ברכות':'ברכות','בית הבחירה':'בית הבחירה','אישות':'אישות','גירושין':'גירושין'}
def rmfile(n):
    n = n.strip()
    if n in ALIAS: return ALIAS[n]
    if n in RMN: return n
    c = [x for x in RMN if x.startswith(n)]
    return c[0] if c else None
W = int(os.environ.get('W', '260'))
def show(tag, t):
    print('   ', tag, '::', (t or 'NONE!!!')[:W].replace('\n', ' '))
def do_sa(part):
    p = part.replace('שו"ע', '', 1).strip()
    p = p.replace('ורמ"א', '').replace('רמ"א', '').strip()
    ch = 'oc'
    for kk, v in CH.items():
        if p.startswith(kk): ch = v; p = p[len(kk):].strip()
    S = sa(ch); sim = None
    for item in p.split(','):
        it = item.strip().split()
        if not it: continue
        if len(it) >= 2: sim = k(it[0]); seifs = ' '.join(it[1:])
        else: seifs = it[0]
        for se in rng(seifs):
            show(f'SA-{ch} {sim}:{se}', S.get((sim, se)))
def do_rm(part):
    p = part.replace('רמב"ם', '', 1).strip()
    for sub in p.split(';'):
        sub = sub.strip()
        m = re.match(r"(.+?)\s+(\S+?),(.+)$", sub)
        if not m: print('    BADRM', sub); continue
        f = rmfile(m.group(1));
        if not f: print('    NOFILE', m.group(1)); continue
        R = rm(f); c = k(m.group(2))
        for h in m.group(3).split(','):
            for hh in rng(h):
                show(f'RM {f} {c},{hh}', R.get((c, hh)))
def dump_ref(ref):
    for part in ref.split('·'):
        part = part.strip()
        if part.startswith('שו"ע'): do_sa(part)
        elif part.startswith('רמב"ם'): do_rm(part)
        else: print('    ?', part)
if __name__ == '__main__':
    for ln in open(sys.argv[1], encoding='utf-8'):
        if '^^' in ln:
            body, ref = ln.rstrip('\n').split('^^', 1)
            body = re.sub(r'<<.*?>>', '', body)
            print('LINE:', body[-90:], '  ^^', ref)
            dump_ref(ref)
