"""Pasuk text (nikud, no te'amim, kri only, Name as ה׳) from the Otzaria Tanach in /home/claude/cb/tanach."""
import re, os, functools
TD = '/home/claude/cb/tanach'
ALIAS = {'ישעיה': 'ישעיהו', 'ירמיה': 'ירמיהו', 'תהלים': 'תהילים', 'עבדיה': 'עובדיה', 'דה״א': 'דברי הימים א', 'דה״ב': 'דברי הימים ב'}
BOOKS = {os.path.splitext(f)[0] for f in os.listdir(TD)}

def heb2int(s):
    v = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ך':20,'ל':30,'מ':40,'ם':40,'נ':50,'ן':50,'ס':60,'ע':70,'פ':80,'ף':80,'צ':90,'ץ':90,'ק':100,'ר':200,'ש':300,'ת':400}
    return sum(v.get(c, 0) for c in s)

def bookname(b):
    b = b.strip()
    b = ALIAS.get(b, b)
    return b if b in BOOKS else None

@functools.lru_cache(None)
def load(book):
    t = open(f'{TD}/{book}.txt', encoding='utf-8').read()
    d = {}; ch = 0
    for line in t.split('\n'):
        m = re.match(r'<h2>פרק (\S+)</h2>', line)
        if m: ch = heb2int(m.group(1)); continue
        m = re.match(r'\(([א-ת]+)\) (.*)', line)
        if m and ch:
            d[(ch, heb2int(m.group(1)))] = clean(m.group(2))
    return d

def clean(s):
    s = re.sub(r'<span class="mam-kq-k">.*?</span>', '', s)
    s = re.sub(r'<span class="mam-kq-q">\[(.*?)\]</span>', r'\1', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'&[a-z]+;', ' ', s)
    s = re.sub(r'\{[פס]\}', '', s)
    s = re.sub(r'[֑-ֽ֯׀׃͏‌‍]', '', s)  # te'amim, meteg, paseq, sof pasuk, cgj
    s = s.replace('׀', '').replace('\u05C7', '\u05B8')
    def name(m):
        w = m.group(0)
        cons = re.sub(r'[^א-ת]', '', w)
        mm = re.match(r'^([והבלמכש]*)יהוה$', cons)
        if not mm: return w
        i = w.index('י', len(re.match(r'^((?:[והבלמכש][ְ-ׇ]*)*)', w).group(1)) if mm.group(1) else 0)
        return w[:i] + 'ה׳'
    s = re.sub(r'[^\s־]+', name, s)
    return re.sub(r'\s+', ' ', s).strip()

def pasuk(book, ch, v):
    b = bookname(book)
    if not b: return None
    return load(b).get((ch, v))

if __name__ == '__main__':
    for r in [('במדבר', 19, 14), ('תהילים', 125, 3), ('שמואל א', 2, 3), ('בראשית', 2, 4), ('ישעיה', 1, 2), ('יחזקאל', 2, 4)]:
        print(r, pasuk(*r))
