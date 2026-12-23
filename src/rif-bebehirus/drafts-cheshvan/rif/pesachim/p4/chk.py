import re
def check(document):
    calls = {}; notes = {}
    for i, pg in enumerate(document.pages):
        pb = pg._page_box
        def walk(b, infn):
            el = getattr(b, "element", None)
            tag = getattr(b, "element_tag", "")
            cls = el.get("class", "") if el is not None else ""
            fa = infn or (b.__class__.__name__ == "FootnoteAreaBox")
            if el is not None and el.get("id"):
                i_ = el.get("id")
                if fa and re.fullmatch(r"[rh]\d+", i_):
                    notes.setdefault(i_, set()).add(i)
                if not fa and re.fullmatch(r"(c|hm)\d+", i_):
                    calls.setdefault(i_, set()).add(i)
            for c in getattr(b, "children", []) or []:
                walk(c, fa)
        walk(pb, False)
    bad = []
    for c, ps in calls.items():
        n = ("r" + c[1:]) if c.startswith("c") else ("h" + c[2:])
        if notes.get(n) != ps:
            bad.append((c, sorted(ps), sorted(notes.get(n, []))))
    import collections
    pc=collections.defaultdict(list)
    for c,ps in calls.items():
        for x in ps: pc[x].append(c)
    print({k:sorted(v,key=lambda s:int(re.sub(r'\D','',s))) for k,v in sorted(pc.items())})
    return bad
