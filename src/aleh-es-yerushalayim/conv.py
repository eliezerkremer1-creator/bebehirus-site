#!/usr/bin/env python3
"""Convert the kuntres docx files into LaTeX fragments."""
import zipfile, re, sys
from lxml import etree

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
SRC = '/home/claude/aleh/src/'
OUT = '/home/claude/aleh/tex/'


def esc(s):
    s = s.replace('\\', '/')
    for a, b in [('{', '\\{'), ('}', '\\}'), ('$', '\\$'), ('&', '\\&'), ('#', '\\#'),
                 ('%', '\\%'), ('_', '\\_'), ('^', '\\^{}'), ('~', '\\textasciitilde{}')]:
        s = s.replace(a, b)
    s = s.replace('⁴', '\\textsuperscript{4}').replace('⁵', '\\textsuperscript{5}')
    s = s.replace(' -- ', ' – ').replace('\u200f', '').replace('\u200e', '').replace('\u00a0', ' ')
    return s


def onoff(el):
    if el is None:
        return None
    v = el.get(W + 'val')
    return v not in ('0', 'false', 'off')


class Doc:
    def __init__(self, name):
        z = zipfile.ZipFile(SRC + name + '.docx')
        self.x = etree.fromstring(z.read('word/document.xml'))
        self.cstyles = {}
        self.pstyles = {}
        st = etree.fromstring(z.read('word/styles.xml'))
        for s in st.findall(W + 'style'):
            sid = s.get(W + 'styleId')
            rp = s.find(W + 'rPr')
            d = {}
            if rp is not None:
                b = onoff(rp.find(W + 'b'))
                if b is None:
                    b = onoff(rp.find(W + 'bCs'))
                i = onoff(rp.find(W + 'i'))
                if i is None:
                    i = onoff(rp.find(W + 'iCs'))
                if b is not None: d['b'] = b
                if i is not None: d['i'] = i
                sz = rp.find(W + 'szCs')
                if sz is None: sz = rp.find(W + 'sz')
                if sz is not None: d['sz'] = int(sz.get(W + 'val')) / 2
            pp = s.find(W + 'pPr')
            nm = s.find(W + 'name')
            d['name'] = nm.get(W + 'val') if nm is not None else sid
            if s.get(W + 'type') == 'character':
                self.cstyles[sid] = d
            else:
                self.pstyles[sid] = d
        self.fn = {}
        if 'word/footnotes.xml' in z.namelist():
            fx = etree.fromstring(z.read('word/footnotes.xml'))
            for f in fx.findall(W + 'footnote'):
                if f.get(W + 'type') in ('separator', 'continuationSeparator', 'continuationNotice'):
                    continue
                self.fn[f.get(W + 'id')] = f.findall(W + 'p')

    def paras(self):
        body = self.x.find(W + 'body')
        return [p for p in body.iter(W + 'p')]

    def pinfo(self, p):
        ppr = p.find(W + 'pPr')
        al, style = None, 'Normal'
        if ppr is not None:
            j = ppr.find(W + 'jc')
            if j is not None: al = j.get(W + 'val')
            ps = ppr.find(W + 'pStyle')
            if ps is not None: style = ps.get(W + 'val')
        num = ppr is not None and ppr.find('.//' + W + 'numPr') is not None
        sname = self.pstyles.get(style, {}).get('name', style)
        return al, sname, num, self.pstyles.get(style, {})

    def runs(self, p, pdef=None):
        """yield (kind, text, b, i, sz) kind in t/fn"""
        pdef = pdef or {}
        for r in p.iter(W + 'r'):
            # skip runs inside footnoteReference? they are inside r already
            rpr = r.find(W + 'rPr')
            b = pdef.get('b', False); i = pdef.get('i', False); sz = pdef.get('sz')
            if rpr is not None:
                rs = rpr.find(W + 'rStyle')
                if rs is not None:
                    cs = self.cstyles.get(rs.get(W + 'val'), {})
                    b = cs.get('b', b); i = cs.get('i', i); sz = cs.get('sz', sz)
                for tag, key in (('b', 'b'), ('bCs', 'b'), ('i', 'i'), ('iCs', 'i')):
                    v = onoff(rpr.find(W + tag))
                    if v is not None:
                        if key == 'b': b = v
                        else: i = v
                s = rpr.find(W + 'szCs')
                if s is None: s = rpr.find(W + 'sz')
                if s is not None: sz = int(s.get(W + 'val')) / 2
            for c in r:
                if c.tag == W + 't':
                    yield ('t', c.text or '', b, i, sz)
                elif c.tag == W + 'tab':
                    yield ('t', ' ', b, i, sz)
                elif c.tag == W + 'br':
                    yield ('br', '', b, i, sz)
                elif c.tag == W + 'footnoteReference':
                    yield ('fn', c.get(W + 'id'), b, i, sz)
                elif c.tag == W + 'drawing' or c.tag == W + 'pict':
                    yield ('img', '', b, i, sz)

    def ptext(self, p):
        return ''.join(t for k, t, *_ in self.runs(p) if k == 't')


def fmt_runs(doc, runs, mode, fnmode='inline', fnbuf=None):
    """runs -> latex string. mode: body|tefila. fnmode inline|mark"""
    out = []
    cur = None
    buf = ''

    def style_of(b, i, sz):
        if mode == 'tefila':
            if sz is not None and sz <= 10.5:
                return 'tsmall'
            return 'tmain' if (b or (sz is not None and sz >= 13.5)) else 'tinst'
        return 'b' if b else 'n'

    def flush():
        nonlocal buf
        if not buf:
            return
        if cur == 'b':
            out.append('\\textbf{' + buf + '}')
        elif cur == 'tinst':
            out.append('\\tinst{' + buf + '}')
        elif cur == 'tsmall':
            out.append('\\tsmall{' + buf + '}')
        else:
            out.append(buf)
        buf = ''

    for k, t, b, i, sz in runs:
        if k == 't':
            s = style_of(b, i, sz)
            if not t.strip() and cur is not None:
                buf += esc(t)
                continue
            if s != cur:
                flush(); cur = s
            buf += esc(t)
        elif k == 'br':
            flush(); out.append('\\\\ ')
        elif k == 'fn':
            flush()
            body = footnote_tex(doc, t)
            if fnmode == 'inline':
                out.append('\\footnote{' + body + '}')
            else:
                out.append('\\BoxFnMark{}')
                fnbuf.append(body)
    flush()
    s = ''.join(out)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def footnote_tex(doc, fid):
    ps = doc.fn.get(fid, [])
    parts = []
    for p in ps:
        t = fmt_runs(doc, list(doc.runs(p)), 'body')
        if t.strip():
            parts.append(t)
    return '\\par '.join(parts)


def is_italic_para(doc, p):
    rs = [r for r in doc.runs(p) if r[0] == 't' and r[1].strip()]
    n = sum(len(r[1]) for r in rs) or 1
    return sum(len(r[1]) for r in rs if r[3]) / n >= 0.8


def bold_frac(doc, p):
    rs = [r for r in doc.runs(p) if r[0] == 't' and r[1].strip()]
    n = sum(len(r[1]) for r in rs) or 1
    return sum(len(r[1]) for r in rs if r[2]) / n


def max_size(doc, p, pdef):
    s = [r[4] for r in doc.runs(p, pdef) if r[0] == 't' and r[1].strip() and r[4]]
    return max(s) if s else (pdef.get('sz') or 12)


def has_fn(doc, p):
    return any(r[0] == 'fn' for r in doc.runs(p))


INYAN_RE = re.compile(r"^\s*ענין\s+[א-ת]['׳]?\s*\.?\s*$")


def convert_maamar(name, start=0, end=None, label=None, title_override=None, skip_header=False,
                   band=False, epigraph=False, italic_box=True, ornament=True, skip_epihead=False):
    """Return LaTeX for paragraphs [start,end) of a maamar-type docx."""
    d = Doc(name)
    ps = d.paras()[start:end]
    out = []
    state = None          # last emitted kind
    box = []              # pending italic box paragraphs (latex) 
    boxfn = []
    in_list = False
    items = []

    info = []
    for p in ps:
        al, sname, num, pdef = d.pinfo(p)
        txt = d.ptext(p).strip()
        imgs = any(r[0] == 'img' for r in d.runs(p))
        if not txt and not imgs:
            continue
        info.append((p, al, sname, num, pdef, txt))

    flags = {'intro': False, 'body': False}

    def close_box():
        nonlocal box, boxfn
        if box:
            if not flags['body']:
                flags['intro'] = True
            out.append('\\begin{IntroBlock}\n' + '\n\n'.join(para for para, fns in box) + '\n\\end{IntroBlock}')
            box, boxfn = [], []

    def body_start():
        if not flags['body']:
            if flags['intro'] and ornament:
                out.append('\\StartOrnament')
            flags['body'] = True

    epi = []

    def close_epi():
        if epi:
            out.append('\\begin{epibox}\n' + '\n\\EpiSep\n'.join(epi) + '\n\\end{epibox}')
            epi.clear()

    def close_list():
        nonlocal in_list
        if in_list:
            out.append('\\end{enumerate}' + ('\\end{SmallText}' if flags.get('smalllist') else ''))
            in_list = False
            if not flags['body']:
                flags['intro'] = True

    header = {'label': None, 'title': None, 'sub': []}

    def flush_header():
        if header['title'] or header['label']:
            lab = label or header['label'] or ''
            tit = title_override or header['title'] or ''
            if not skip_header:
                out.append('\\Inyan{%s}{%s}{%s}' % (lab, tit, ' \\\\ '.join(header['sub'])))
            header['label'] = None; header['title'] = None; header['sub'] = []

    nums = [x[3] for x in info]
    for idx, (p, al, sname, num, pdef, txt) in enumerate(info):
        runs = list(d.runs(p, pdef))
        it = is_italic_para(d, p)
        bf = bold_frac(d, p)
        ms = max_size(d, p, pdef)
        centered = al == 'center'
        short = len(txt) < 160 and not has_fn(d, p)
        # --- headers
        if centered and INYAN_RE.match(txt):
            close_box(); close_list(); flush_header()
            header['label'] = esc(txt)
            continue
        if header['title'] is None and centered and short and (header['label'] is not None or (ms >= 15.5 and not epigraph)):
            header['title'] = fmt_runs(d, runs, 'body').replace('\\textbf{', '{').replace('–', '-')
            continue
        if header['title'] is not None and centered and short and len(header['sub']) < 2 and txt not in ('דברי פתיחה', 'דברי הקדמה'):
            header['sub'].append(fmt_runs(d, runs, 'body').replace('\\textbf{', '{').replace('–', '-'))
            continue
        if header['title'] is not None:
            flush_header()
            # a short non-centered line directly after title -> byline
            if short and len(txt) < 110 and not it and ms < 13.5 and bf < 0.5:
                out.append('\\Byline{%s}' % fmt_runs(d, runs, 'body'))
                continue
        # list paragraphs
        if num:
            neigh = (idx > 0 and nums[idx - 1]) or (idx + 1 < len(nums) and nums[idx + 1])
            if neigh and not epigraph:
                close_box()
                if not in_list:
                    flags['smalllist'] = not flags['body']
                    out.append(('\\begin{SmallText}' if flags['smalllist'] else '') + ('\\begin{enumerate}[resume*=topics]' if items else '\\begin{enumerate}[series=topics]'))
                    items.append(1)
                    in_list = True
                out.append('\\item{} ' + fmt_runs(d, runs, 'body').replace('\\textbf{', '{'))
                continue
            else:
                close_list()
                if it:
                    box.append(('\\BoxHead{%s}' % fmt_runs(d, runs, 'body').replace('\\textbf{', '{'), []))
                else:
                    close_box(); body_start()
                    out.append('\\SubHead{%s}' % fmt_runs(d, runs, 'body').replace('\\textbf{', '{'))
                continue
        close_list()
        # sub heads
        if short and (ms >= 13.5 or (bf >= 0.95 and len(txt) < 90)) and not epigraph:
            hd = fmt_runs(d, runs, 'body').replace('\\textbf{', '{')
            nxt_it = italic_box and idx + 1 < len(info) and is_italic_para(d, info[idx + 1][0])
            if box and nxt_it:
                box.append(('\\BoxHead{%s}' % hd, []))
            else:
                close_box()
                if not box and nxt_it:
                    # heading that opens an italic block goes inside the box
                    box.append(('\\BoxHead{%s}' % hd, []))
                else:
                    body_start()
                    out.append(('\\CSubHead{%s}' if centered else '\\SubHead{%s}') % hd)
            continue
        if epigraph:
            if centered and short:
                if not skip_epihead:
                    close_epi()
                    out.append('\\EpiHead{%s}' % fmt_runs(d, runs, 'body').replace('\\textbf{', '{').replace('–', '-'))
            else:
                epi.append(fmt_runs(d, runs, 'body'))
            continue
        if it and italic_box:
            box.append((fmt_runs(d, runs, 'body'), []))
            continue
        close_box(); body_start()
        body = fmt_runs(d, runs, 'body')
        if centered and short:
            out.append('\\begin{center}' + body + '\\end{center}')
        else:
            out.append(body)
    close_box(); close_list(); close_epi(); flush_header()
    return '\n\n'.join(out) + '\n'


def convert_tefila(name, start=0, end=None, centered_default=False, skip=()):
    d = Doc(name)
    ps = d.paras()
    out = []
    for pi, p in enumerate(ps):
        if pi < start or (end is not None and pi >= end) or pi in skip:
            continue
        al, sname, num, pdef = d.pinfo(p)
        txt = d.ptext(p).strip()
        if not txt:
            continue
        runs = list(d.runs(p, pdef))
        bf = bold_frac(d, p)
        ms = max_size(d, p, pdef)
        centered = al == 'center'
        nikud = bool(re.search('[\u05b0-\u05c7]', txt))
        if ms >= 15.5 and len(txt) < 120 and not nikud:
            out.append('\\TefTitle{%s}' % esc(txt))
            continue
        if bf < 0.2 and not nikud and len(txt) < 90:
            out.append('\\TefHead{%s}' % esc(txt))
            continue
        body = fmt_runs(d, runs, 'tefila')
        if centered:
            out.append('\\begin{TefCenter}' + body + '\\end{TefCenter}')
        else:
            out.append('\\TefPar{' + body + '}')
    return '\n\n'.join(out) + '\n'
