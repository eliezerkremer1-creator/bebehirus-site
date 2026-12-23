#!/usr/bin/env python3
"""build.py <list>  -> whole-masechta booklet PDF.
list file: first line  MK|מסכת|מַסֶּכֶת מנוקד
           then lines  bk|qfile1,qfile2   (perakim in order)
Output: final/מסכת <מסכת> - כל המסכת - גמרא מסודרת עם שאלות.pdf"""
import sys, os, re, json, glob, asyncio, html
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
sys.path.insert(0, D)
from tanach import pasuk, bookname, heb2int

ORD = ['', 'ראשון', 'שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שביעי', 'שמיני', 'תשיעי', 'עשירי', 'אחד עשר', 'שנים עשר', 'שלשה עשר', 'ארבעה עשר', 'חמשה עשר', 'ששה עשר', 'שבעה עשר']
NOBOLD = r'(?:ת״ר|תנו רבנן|תניא|תנא|תני|איתמר|מתיבי|ורמינהו|ורמינהי|אידך|תנן|ת״ש|תא שמע|דתניא|דתנן|והתניא|תניא נמי הכי|א״ל|אמר ליה|אמר לו|אמרו לו|אמרו ליה|אמר להו|אמר להן|אמרה ליה|אמרי|איכא דאמרי|אמר מר|אמר קרא|א״ק)'

def ref_keys(inner):
    """'במדבר יט, יד' or 'ויקרא כה, יז, לו' -> [(book,ch,v),...] or None if not a ref"""
    m = re.match(r'^\s*(.+?) ([א-ת]{1,3}), ?([א-ת]{1,3}(?:, ?[א-ת]{1,3})*)\s*$', inner)
    if not m or not bookname(m.group(1)): return None
    book = m.group(1); ch = heb2int(m.group(2)); vs = [heb2int(x.strip()) for x in m.group(3).split(',')]
    if len(vs) > 2: vs = vs[:1]
    return [(book, ch, v) for v in vs]

NOTES = {}
def note_key(book, ch, v, chs, vs):
    k = f'{book}|{ch}|{v}'
    if k not in NOTES:
        t = pasuk(book, ch, v)
        if not t: print('NO PASUK', book, ch, v); return None
        NOTES[k] = f'<b>{book} {chs}, {vs}</b> {html.escape(t)}'
    return k

def render_line(s):
    """returns html, list of note keys"""
    keys = []
    s = re.sub(r'(?<=[א-ת])"(?=[א-ת])', '״', s)
    s = html.escape(s, quote=False)
    def ref(m):
        inner = m.group(2)
        rk = ref_keys(inner)
        if rk is None:
            return m.group(0) if m.group(1) == '(' else inner
        mm = re.match(r'^\s*(.+?) ([א-ת]{1,3}), ?(.*)$', inner)
        vs = [x.strip() for x in mm.group(3).split(',')]
        for (b, c, v), vh in zip(rk, vs):
            k = note_key(b, c, v, mm.group(2), vh)
            if k: keys.append(k)
        return f'<span class="ref">({inner})</span>'
    s = re.sub(r'(\(|⟦)([^()⟦⟧]*)(?:\)|⟧)', ref, s)
    def bold(m):
        t = m.group(1)
        if re.fullmatch(NOBOLD + r'[:,]?', t.strip()): return t
        return f'<b>{t}</b>'
    s = re.sub(r'\*\*(.+?)\*\*', bold, s)
    s = s.replace('**', '')
    return s, keys


def cons(s): return re.sub(r'[^א-ת ]', '', re.sub(r'\s+', ' ', re.sub(r'[\u0591-\u05C7]', '', s.replace('־', ' '))))
def int2heb(n):
    out = ''
    for v, c in ((400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')):
        while n >= v: out += c; n -= v
    return out.replace('יה', 'טו').replace('יו', 'טז')
def _words(t):
    pw = set()
    for w in cons(t).split(): pw |= {w, w[1:] if len(w) > 2 else w, w.replace('ו', '').replace('י', '')}
    return pw
def _hits(ws, pw): return sum(1 for w in ws if w in pw or w[1:] in pw or w.replace('ו', '').replace('י', '') in pw)
def _strict(ws, t):
    pw = set(cons(t).split())
    return sum(1 for w in ws if w in pw or (len(w) > 3 and w[1:] in pw))
NOFIX = {('ber9', 'שמות לא, ב')}
def check_refs(bk, text):
    """verify that the words after each ref are in the pasuk; fix the verse number when a nearby verse matches. returns fixed text"""
    reps = []
    for m in re.finditer(r'(\(|⟦)([^()⟦⟧]*)(?:\)|⟧)', text):
        rk = ref_keys(m.group(2))
        if not rk: continue
        after = re.sub(r'\{[^}]*\}|\*\*|\([^)]*\)|⟦[^⟧]*⟧', ' ', text[m.end():m.end() + 120])
        ws = [w for w in cons(after).split() if len(w) > 1][:3]
        pw = set()
        for b, c, v in rk: pw |= _words(pasuk(b, c, v) or '')
        need = min(2, len(ws))
        if _hits(ws, pw) >= need: continue
        b, c, v = rk[0]; best = None
        if not pasuk(b, c, v) and bookname(b) == 'שמות' and c == 20 and pasuk(b, c, v - 3): best = v - 3
        if not best and bookname(b) == 'שמות' and c == 20 and v >= 17 and pasuk(b, c, v - 3) and _hits(ws, _words(pasuk(b, c, v - 3))) >= need: best = v - 3
        if not best and len(ws) >= 2:
            for dv in (1, -1, 2, -2, 3, -3, 4, -4, 5, -5):
                t = pasuk(b, c, v + dv)
                if t and len(ws) == 3 and _strict(ws, t) == 3: best = v + dv; break
        if (bk, m.group(2)) in NOFIX: best = None
        if best and len(rk) == 1:
            mm = re.match(r'^(\s*.+? [א-ת]{1,3}, ?)', m.group(2))
            newin = mm.group(1) + int2heb(best)
            print('REFFIX', bk, m.group(2), '->', newin, '|', ' '.join(ws))
            reps.append((m.start(2), m.end(2), newin))
        else:
            print('REFCHECK', bk, m.group(2), '|', ' '.join(ws), '|', (pasuk(*rk[0]) or 'NONE')[:40])
    for a, e, t in reversed(reps): text = text[:a] + t + text[e:]
    return text

def perek_items(bk, qfiles, last, masname):
    meta = open(f'{bk}/meta.txt', encoding='utf-8').read().split('\n')
    name, pn = meta[1].strip(), int(meta[2])
    hdr = {'name': name, 'ord': 'פרק ' + ORD[pn], 'mas': masname}
    items = [{'t': 'newpage', 'hdr': hdr}]
    outs = sorted(glob.glob(f'{bk}/chunks/o*.txt'))
    text = '\n\n'.join(open(f, encoding='utf-8').read().strip('\n') for f in outs)
    text = check_refs(bk, text)
    pend = []
    first_amud = last_amud = None
    for raw in text.split('\n'):
        line = raw.strip()
        if not line:
            if items[-1]['t'] not in ('gap', 'newpage', 'lbl'): items.append({'t': 'gap'})
            continue
        amuds = re.findall(r'\{G:([^}]+)\}', line)
        line = re.sub(r'\s*\{G:[^}]+\}\s*', ' ', line).strip()
        amuds = pend + amuds; pend = []
        if amuds:
            first_amud = first_amud or amuds[0]; last_amud = amuds[-1]
        if not line or re.fullmatch(r'[\[\]\s]*', line):
            pend = amuds; continue
        mm = re.fullmatch(r'(גמ׳?|גמרא|מתני׳?)[:.]?', re.sub(r'\*\*', '', line))
        if mm: line = '{LBL:%s}' % ('גמרא' if mm.group(1).startswith('גמ') else 'משנה')
        parts = re.split(r'\s*\{LBL:([^}]+)\}\s*', line)
        for i, p in enumerate(parts):
            if i % 2 == 1:
                if items[-1]['t'] == 'gap' and len(items) > 1 and items[-2]['t'] == 'newpage': items.pop()
                items.append({'t': 'lbl', 'h': p}); continue
            p = p.strip()
            if not p or re.fullmatch(r'[\[\]\s]*', p): continue
            h, keys = render_line(p)
            it = {'t': 'line', 'h': h, 'n': keys}
            if amuds: it['a'] = amuds[-1]; it['af'] = amuds[0]; amuds = []
            items.append(it)
        if amuds: pend = amuds
    while items[-1]['t'] == 'gap': items.pop()
    had = f'הדרן עלך {name}' + (f' וסליקא לה מסכת {masname}' if last else '')
    items.append({'t': 'hadran', 'h': had})
    # questions
    items.append({'t': 'newpage', 'hdr': hdr, 'q': 1})
    items.append({'t': 'qtitle', 'h': 'שאלות לחזרה'})
    nq = 0
    for qf in qfiles:
        for l in open(qf, encoding='utf-8').read().split('\n'):
            l = l.strip()
            if l.startswith('@'):
                d = l[1:].strip(); items.append({'t': 'qdaf', 'h': 'דף ' + d}); k = 0
            elif l.startswith('-'):
                k += 1; nq += 1
                items.append({'t': 'q', 'h': f'<b>{k}.</b> ' + html.escape(l[1:].strip(), quote=False)})
    return items, first_amud, last_amud, nq

CSS = open(os.path.join(D, 'book.css'), encoding='utf-8').read()
JS = open(os.path.join(D, 'paginate.js'), encoding='utf-8').read()

def main():
    lst = [l for l in open(sys.argv[1], encoding='utf-8').read().split('\n') if l.strip()]
    mk, mas, masv = lst[0].split('|')
    rows = [l.split('|') for l in lst[1:]]
    allitems = []; fa = la = None; tq = 0
    for i, (bk, qf) in enumerate(rows):
        its, a0, a1, nq = perek_items(bk, qf.split(','), i == len(rows) - 1, mas)
        allitems += its; fa = fa or a0; la = a1; tq += nq
        print(bk, len([x for x in its if x['t'] == 'line']), 'lines', nq, 'questions')
    def heb_amud(a): return a.replace('.', '.').replace(':', ':')
    cover = {'mas': masv, 'sub': 'כָּל הַמַּסֶּכֶת', 'dafim': f'דַּף {fa} – דַּף {la}'}
    data = {'items': allitems, 'notes': NOTES, 'cover': cover}
    tpl = open(os.path.join(D, 'book.html'), encoding='utf-8').read()
    page = tpl.replace('/*CSS*/', CSS).replace('/*DATA*/', 'const DATA=' + json.dumps(data, ensure_ascii=False) + ';').replace('/*JS*/', JS)
    os.makedirs('out', exist_ok=True); os.makedirs('final', exist_ok=True)
    hp = os.path.abspath(f'out/{mk}.html'); open(hp, 'w', encoding='utf-8').write(page)
    pdf = f'final/מסכת {mas} - כל המסכת - גמרא מסודרת עם שאלות.pdf'
    asyncio.run(render(hp, pdf))
    print('wrote', pdf, 'questions', tq)

async def render(hp, pdf):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page()
        pg.on('console', lambda m: print('JS:', m.text) if not m.text.startswith('[dbg]') else None)
        await pg.goto('file://' + hp)
        await pg.wait_for_selector('body[data-done]', timeout=3600000)
        info = await pg.evaluate('window.INFO')
        print('pages', info)
        await pg.pdf(path=pdf, format='A4', print_background=True, prefer_css_page_size=True)
        await b.close()

if __name__ == '__main__':
    main()
