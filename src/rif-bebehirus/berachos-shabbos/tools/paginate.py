"""paginate.py N : explicit page-by-page layout of perek N.
Each page = a set of whole source lines in two balanced columns, and below them that page's notes:
all hagahot first (in order), then all Rashi (in order). Every note is on the page of its number by
construction. A page takes as many lines as fit; a long hagaha that would leave a big empty space is
continued on the next page ("המשך")."""
import os, re, sys, json, subprocess, html as H
from weasyprint import HTML

R = '/home/claude/rif'; N = sys.argv[1]; D = os.environ.get('RIF_DIR', f'{R}/p{N}')
S = '/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
TITLE = open(os.environ.get('RIF_TITLE_FILE', f'{R}/p2/work_rr/title{N}.txt'), encoding='utf-8').read().strip()
TAG = os.environ.get('RIF_TAG', '') + N
tmp = f'{S}pg{TAG}.html'
json.dump({}, open(f'{S}pgo{TAG}.json', 'w'))
env = {**os.environ, 'RIF_TITLE': TITLE, 'HG_ORDER': f'{S}pgo{TAG}.json', 'HG_INFO': f'{S}pgi{TAG}.json', 'HG_HTMLONLY': tmp}
p = subprocess.run(['python3', f'{R}/p9/build2.py', f'rif{N}.txt', 'body.pdf'], cwd=D, env=env, capture_output=True, text=True)
if p.returncode: print(p.stdout[-800:], p.stderr[-1500:]); sys.exit(1)
text = open(tmp, encoding='utf-8').read(); meta = json.load(open(tmp + '.json'))
css, hadran = meta['css'], meta['hadran']

NOTE = re.compile(r'<span class="fn (rs|hn)[^"]*" id="(r|h)(\d+)">(.*?)</span>', re.S)
paras = []
for m in re.finditer(r'<p class="([^"]*)" id="L(\d+)">(.*?)</p>', text, re.S):
    cls, ln, body = m.group(1), int(m.group(2)), m.group(3)
    notes = [(n.group(2), int(n.group(3)), n.group(4)) for n in NOTE.finditer(body)]
    body = NOTE.sub('', body)
    cls = ' '.join(c for c in cls.split() if c not in ('cb', 'pb'))
    paras.append({'cls': cls, 'ln': ln, 'body': body, 'notes': notes})

extra = """
.cols { column-fill: balance; }
.pg { position: relative; }
.fns { border-top: .6pt solid #000; padding-top: 2mm; margin-top: 3mm; }
.fns .fn { float: none; display: block; }
.final .pg { height: 252mm; break-after: page; }
.final .pg:last-child { break-after: auto; }
.final .fns { position: absolute; bottom: 0; left: 0; right: 0; }
.cont { text-indent: 0 !important; }
.hlast2 { border-bottom: .6pt solid #000; padding-bottom: 1.5mm; margin-bottom: 1.5mm; }
"""
css = css + extra

def note_html(kind, num, inner, cont=False):
    if kind == 'h':
        return f'<div class="fn hn">{inner}</div>'
    return f'<div class="fn rs">{inner}</div>'

def page_html(items, carry=None, with_hadran=False):
    """items: list of para dicts; carry: (num, html) continuation of a hagaha from the previous page."""
    body = ''.join(f'<p class="{x["cls"]}">{x["body"]}</p>' for x in items)
    hs = [(n, h) for x in items for (k, n, h) in x['notes'] if k == 'h']
    rs = [(n, h) for x in items for (k, n, h) in x['notes'] if k == 'r']
    hs = sorted(hs, key=lambda t: t[0]); rs = sorted(rs, key=lambda t: t[0])
    hn = ([('c', carry[1])] if carry and carry[0] == 'h' else []) + [(n, h) for n, h in hs]
    if carry and carry[0] == 'r': rs = [(0, carry[1])] + rs
    fns = ''
    for i, (_, h) in enumerate(hn):
        fns += f'<div class="fn hn{" hlast2" if i == len(hn) - 1 and rs else ""}">{h}</div>'
    fns += ''.join(f'<div class="fn rs">{h}</div>' for _, h in rs)
    had = hadran if with_hadran else ''
    return f'<div class="pg"><div class="cols">{body}</div>{had}' + (f'<div class="fns">{fns}</div>' if fns else '') + '</div>'

def doc(pages_html, final=False):
    return (f"<html lang='he' dir='rtl'><head><meta charset='utf-8'><style>{css}</style></head>"
            f"<body class='{'final' if final else ''}'>{''.join(pages_html)}</body></html>")

def fits(items, carry=None, with_hadran=False):
    d = HTML(string=doc([page_html(items, carry, with_hadran)])).render()
    return len(d.pages) == 1

def split_hagaha(inner, nwords):
    """split a hagaha note's inner html after nwords words (not inside a tag)."""
    toks = re.split(r'(\s+)', inner); out = []; w = 0; depth = 0
    for i, t in enumerate(toks):
        out.append(t)
        depth += t.count('<b') - t.count('</b>')
        if not t.isspace() and t: w += 1
        if w >= nwords and depth == 0 and not t.isspace():
            rest = ''.join(toks[i + 1:]).strip()
            return ''.join(out), rest
    return inner, ''


def split_para(x, nwords):
    """split para dict x after nwords words (only at top-level spaces). returns (a, b) or None."""
    toks = re.split(r'(<[^>]+>|\s+)', x['body']); depth = 0; w = 0; cut = None
    for i, tk in enumerate(toks):
        if tk.startswith('<'):
            if tk.startswith('</'): depth -= 1
            elif not tk.endswith('/>'): depth += 1
            continue
        if tk.isspace() or not tk:
            if depth == 0 and w >= nwords: cut = i; break
            continue
        w += 1
    if cut is None: return None
    A = ''.join(toks[:cut]); B = ''.join(toks[cut + 1:]).strip()
    if len(re.sub(r'<[^>]+>', ' ', B).split()) < 2: return None
    callsA = set(re.findall(r'id="(c\d+|hm\d+)"', A))
    def inA(k, n): return (('c%d' if k == 'r' else 'hm%d') % n) in callsA
    a = dict(x); a['body'] = A; a['notes'] = [nt for nt in x['notes'] if inA(nt[0], nt[1])]
    b = dict(x); b['body'] = B; b['notes'] = [nt for nt in x['notes'] if not inA(nt[0], nt[1])]
    b['cls'] = ' '.join(c for c in x['cls'].split() if c != 'gap') + ' cont'
    return a, b

def call_words(x):
    toks = re.split(r'(<[^>]+>|\s+)', x['body']); w = 0; out = []
    for tk in toks:
        if tk.startswith('<'):
            m = re.search(r'id="(c\d+|hm\d+)"', tk)
            if m: out.append((m.group(1), w))
            continue
        if tk and not tk.isspace(): w += 1
    return out
def nwords(x): return len(re.sub(r'<[^>]+>', ' ', x['body']).split())
pages = []; i = 0; carry = None
n_par = len(paras)
while i < n_par:
    # largest n such that paras[i:i+n] fits
    lo, hi, best = 1, n_par - i, 0
    # quick upper bound growth
    while lo <= hi:
        mid = (lo + hi) // 2
        if fits(paras[i:i + mid], carry): best = mid; lo = mid + 1
        else: hi = mid - 1
    if best == 0:
        print('WARNING: single line does not fit at', paras[i]['ln'], flush=True); best = 1
    # don't end a page with a heading
    while best > 1 and paras[i + best - 1]['cls'].startswith('h') and i + best < n_par: best -= 1
    newcarry = None
    # fill the page: take as many words of the next line as fit (with their notes); if a long note blocks,
    # print its beginning here and continue it at the top of the next page's notes
    if i + best < n_par and not paras[i + best]['cls'].startswith('h'):
        nxt = paras[i + best]; W = nwords(nxt); lo3, hi3, b3, w3 = 3, W - 2, None, 0
        while lo3 <= hi3:
            m3 = (lo3 + hi3) // 2; sp = split_para(nxt, m3)
            if sp and fits(paras[i:i + best] + [sp[0]], carry): b3, w3 = sp, m3; lo3 = m3 + 1
            else: hi3 = m3 - 1
        took = None
        blk = [(cid, cw) for cid, cw in call_words(nxt) if cw > w3]
        if blk:
            cid, cw = blk[0]; kind = 'r' if cid.startswith('c') else 'h'; num = int(re.sub(r'\D', '', cid))
            note = next((nt for nt in nxt['notes'] if nt[0] == kind and nt[1] == num), None)
            sp = (split_para(nxt, cw) if cw < W - 1 else None) or (dict(nxt), None)
            if note and sp:
                partA, partB = sp
                nw = len(re.sub(r'<[^>]+>', ' ', note[2]).split())
                lo2, hi2, b2 = 8, nw - 5, None
                while lo2 <= hi2:
                    m2 = (lo2 + hi2) // 2; a, rest = split_hagaha(note[2], m2)
                    if not rest: hi2 = m2 - 1; continue
                    trial = dict(partA); trial['notes'] = [((nt[0], nt[1], a + ' ...') if nt is note else nt) for nt in partA['notes']]
                    if fits(paras[i:i + best] + [trial], carry): b2 = (trial, rest); lo2 = m2 + 1
                    else: hi2 = m2 - 1
                if b2:
                    trial, rest = b2
                    lbl = re.match(r'<b class="(?:hl|num)">\(?([^)<]*)\)?</b>', note[2])
                    lab = lbl.group(0) if lbl else ''
                    cont = f'{lab} <b class="hs">המשך:</b> ... {rest}'
                    took = ([trial] + ([partB] if partB else []), (kind, cont))
        if took:
            seg, newcarry = took
            paras[i + best:i + best + 1] = seg; n_par = len(paras); best += 1
            print('  continue note', kind, num, 'on line', nxt['ln'], flush=True)
        elif b3:
            paras[i + best:i + best + 1] = [b3[0], b3[1]]; n_par = len(paras); best += 1
            print('  split line', nxt['ln'], flush=True)
    pages.append((paras[i:i + best], carry))
    print('page', len(pages), 'lines', paras[i]['ln'], '-', paras[i + best - 1]['ln'], flush=True)
    i += best; carry = newcarry

# hadran on the last text page
if hadran:
    last, c = pages[-1]
    if not fits(last, c, True):
        # move lines from the end of the last page to a new page until the hadran fits
        moved = []
        while last and not fits(last, c, True):
            moved.insert(0, last.pop())
        pages[-1] = (last, c)
        pages.append((moved, None))
pages_html = [page_html(it, c, with_hadran=(j == len(pages) - 1 and bool(hadran))) for j, (it, c) in enumerate(pages)]
final = doc(pages_html, final=True)
open(f'{D}/body.html', 'w', encoding='utf-8').write(final)
d = HTML(string=final).render()
d.write_pdf(f'{D}/body.pdf')
print('DONE', len(pages), 'pages planned,', len(d.pages), 'rendered', flush=True)
