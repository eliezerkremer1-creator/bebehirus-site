import sys, re
sys.path.insert(0, '.')
from src import *
B = 'תלמוד בבלי/'
def _isn(c): return '֑' <= c <= 'ׇ'
def seg(l, start=None, end=None):
    """cut a vocalized line from the (nikud-insensitive) start key through the end key, inclusive"""
    if start:
        k = nk(l).find(nk(start)); assert k >= 0, start
        i = [i for i in range(len(l)) if len(nk(l[:i])) == k and (i == len(l) or not _isn(l[i]))][0]
        l = l[i:]
    if end:
        k = nk(l).find(nk(end)); assert k >= 0, end
        k += len(nk(end))
        i = [i for i in range(len(l) + 1) if len(nk(l[:i])) >= k][0]
        while i < len(l) and _isn(l[i]): i += 1
        l = l[:i]
    return l.strip()
def _lt(s): return re.sub(r' +', ' ', re.sub(r'[^א-ת ]', '', nk(s).replace('־', ' '))).strip()
def _lmap(l):
    """letters-only normalized text of l and, for each of its characters, the index in l"""
    out, idx = [], []
    prev_space = True
    for i, c in enumerate(l):
        if '\u0591' <= c <= '\u05C7': continue
        if 'א' <= c <= 'ת': out.append(c); idx.append(i); prev_space = False
        elif c in ' \u05BE' and not prev_space: out.append(' '); idx.append(i); prev_space = True
    return ''.join(out), idx
def seg2(l, start=None, end=None):
    if start:
        n, idx = _lmap(l); k = n.find(_lt(start)); assert k >= 0, start
        l = l[idx[k]:]
    if end:
        n, idx = _lmap(l); e = _lt(end); k = n.find(e); assert k >= 0, end
        j = idx[k + len(e) - 1] + 1
        while j < len(l) and ('\u0591' <= l[j] <= '\u05C7' or l[j] in '.,:;!?״”"\')]'): j += 1
        l = l[:j]
    return l.strip()
def line(f, d, key, start=None, end=None, occ=0):
    ls = [x for x in daf(B + f, d) if _lt(key) in _lt(x)]
    return seg2(ls[occ], start, end)
def V(*a): return verse(*a).replace('יְהֹוָה', 'ה\'').replace('־', ' ')
def betweenL(text, a, b, occ=0):
    """like between, but ignoring nikud, punctuation and spacing differences"""
    n, idx = _lmap(text); a, b = _lt(a), _lt(b)
    i = -1
    for _ in range(occ + 1): i = n.find(a, i + 1)
    assert i >= 0, a
    j = n.find(b, i); assert j >= 0, b
    e = idx[j + len(b) - 1] + 1
    while e < len(text) and ('֑' <= text[e] <= 'ׇ' or text[e] in '.,:;!?״"\')]'): e += 1
    return text[idx[i]:e].strip()
