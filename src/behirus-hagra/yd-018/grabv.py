# grabv: מוצא טקסט מנוקד ב-PDF הסופי לפי עוגנים לא מנוקדים
import re
from blocks import get_blocks, letters
_B = None
def _idx(t): return [i for i, ch in enumerate(t) if 'א' <= ch <= 'ת']
def find_text(a, b=None):
    global _B
    if _B is None: _B = get_blocks()
    la, lb = letters(a), letters(b) if b else None
    for bl in _B:
        t = ' '.join(bl['text']); L = letters(t); m = _idx(t)
        i = L.find(la)
        if i < 0: continue
        if lb:
            j = L.find(lb, i)
            if j < 0: continue
            e = m[j + len(lb) - 1] + 1
        else:
            e = m[i + len(la) - 1] + 1
        s = m[i]
        while e < len(t) and t[e] != ' ' and not ('א' <= t[e] <= 'ת'): e += 1
        return t[s:e]
    raise KeyError('not found: ' + a[:40])
def grabv(path, a, b=None, **k): return find_text(a, b)
