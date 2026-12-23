import re

TN = "/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/tn/"
BOOKS = {"תהלים": "תהילים", "ירמיהו": "ירמיה", "ישעיהו": "ישעיה"}
_cache = {}
MARKS = re.compile(r"[֑-ׇ׳״]")


def verses(book):
    book = BOOKS.get(book, book)
    if book not in _cache:
        import os
        loc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tn", book + ".txt")
        t = open(loc if os.path.exists(loc) else TN + book + ".txt", encoding="utf-8").read()
        d = {}
        for part in re.split(r"<h3>", t)[1:]:
            hdr, body = part.split("</h3>", 1)
            ch = hdr.split("-")[-1].strip()
            for v, txt in re.findall(r"<h4>\{(.+?)\}</h4>\s*\n(.*)", body):
                d[(ch, v)] = txt.strip()
        _cache[book] = d
    return _cache[book]


def norm(w):
    w = MARKS.sub("", w).replace("־", " ")
    w = re.sub(r"[^א-ת ]", "", w)
    return w


def plainkey(w):
    # ignore matres lectionis differences (and final aleph/he)
    k = norm(w).replace("ו", "").replace("י", "").strip()
    if len(k) > 2 and k.endswith("א"):
        k = k[:-1] + "ה"
    return k


def lookup(ref, plain):
    """ref like 'תהלים קמט,ה-ו'; plain = words as quoted. Returns vocalized span or None."""
    m = re.match(r"(.+?) (\S+?),(\S+?)(?:-(\S+))?$", ref)
    book, ch, v1, v2 = m.groups()
    vs = verses(book)
    keys = [v1]
    if v2:
        # consecutive verse letters
        order = [k[1] for k in vs if k[0] == ch]
        i, j = order.index(v1), order.index(v2)
        keys = order[i:j + 1]
    text = " ".join(vs[(ch, k)] for k in keys)
    text = re.sub(r"\([^)]*\)", "", text).replace("[", "").replace("]", "")
    text = text.replace("׃", "").replace("׀", "").replace("׆", "")
    text = re.sub(r"\s+", " ", text)
    # tokens split on space and maqaf, keep maqaf attached to previous
    toks = re.findall(r"[^\s־]+־?", text)
    def key(t):
        n = norm(t).strip()
        if n in ("יהוה", "אדני"):
            return "ה"
        if n.endswith("יהוה") and len(n) <= 6:
            return plainkey(n[:-4]) + "ה"
        return plainkey(t)
    tk = [key(t) for t in toks]
    want = ["ה" if norm(w).strip() in ("יי", "ה", "יהוה") else plainkey(w) for w in plain.replace("'", "").split() if plainkey(w) or norm(w).strip() == "יי"]
    # special: ה' == יהוה
    tk2 = tk
    want2 = ["ה" if w == "ה" else w for w in want]
    n = len(want2)
    for i in range(len(tk2) - n + 1):
        if tk2[i:i + n] == want2:
            span = toks[i:i + n]
            out = ""
            for t in span:
                n0 = norm(t).strip()
                if n0 in ("יהוה", "אדני"):
                    t = "ה׳" + ("־" if t.endswith("־") else "")
                elif n0.endswith("יהוה") and len(n0) <= 6:
                    t = t[:t.index("י")] + "ה׳"
                out += t if t.endswith("־") else t + " "
            return out.strip().rstrip("־")
    return None
