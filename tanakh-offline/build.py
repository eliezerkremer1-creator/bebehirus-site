#!/usr/bin/env python3
"""Builds tanakh.html (a single offline file) from OSHB (WLC text + morphology) and the OSHB Hebrew lexicon.

Usage: python3 build.py <morphhb-dir> <HebrewLexicon-dir> <out.html>   (fonts are read from ./fonts/*.woff2)
"""
import sys, re, json, base64, xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from parshiyot import PARSHIYOT, ALIYOT

morph, lexd, out = map(Path, sys.argv[1:4])
HERE = Path(__file__).parent

# ---------- books in Tanakh order: (file, hebrew name) ----------
BOOKS = [
 ("Gen","בראשית"),("Exod","שמות"),("Lev","ויקרא"),("Num","במדבר"),("Deut","דברים"),
 ("Josh","יהושע"),("Judg","שופטים"),("1Sam","שמואל א"),("2Sam","שמואל ב"),("1Kgs","מלכים א"),("2Kgs","מלכים ב"),
 ("Isa","ישעיהו"),("Jer","ירמיהו"),("Ezek","יחזקאל"),("Hos","הושע"),("Joel","יואל"),("Amos","עמוס"),("Obad","עובדיה"),
 ("Jonah","יונה"),("Mic","מיכה"),("Nah","נחום"),("Hab","חבקוק"),("Zeph","צפניה"),("Hag","חגי"),("Zech","זכריה"),("Mal","מלאכי"),
 ("Ps","תהלים"),("Prov","משלי"),("Job","איוב"),("Song","שיר השירים"),("Ruth","רות"),("Lam","איכה"),("Eccl","קהלת"),
 ("Esth","אסתר"),("Dan","דניאל"),("Ezra","עזרא"),("Neh","נחמיה"),("1Chr","דברי הימים א"),("2Chr","דברי הימים ב"),
]
SECTIONS = {0:"תורה",5:"נביאים",26:"כתובים"}

LET = re.compile(r"[א-ת]")
def consonants(s): return "".join(LET.findall(s))

# ---------- lexicon: strong number -> (root letters, english gloss) ----------
NS = {"n": "http://openscriptures.github.com/morphhb/namespace"}
lex = ET.parse(lexd / "LexicalIndex.xml").getroot()
entries = {}
for e in lex.iter("{%s}entry" % NS["n"]):
    w = e.find("n:w", NS); x = e.find("n:xref", NS); et = e.find("n:etym", NS)
    entries[e.get("id")] = dict(
        w=(w.text or "") if w is not None else "",
        pos=(e.findtext("n:pos", "", NS)),
        d=(e.findtext("n:def", "", NS)),
        strong=(x.get("strong") if x is not None else None),
        aug=(x.get("aug") if x is not None else None),
        etype=et.get("type") if et is not None else None,
        eroot=et.get("root") if et is not None else None,
        eref=(et.text or "").split() if et is not None else [])

def resolve(eid, depth=0):
    e = entries.get(eid)
    if not e or depth > 6: return None
    if e["eroot"]: return consonants(e["eroot"])
    if e["etype"] == "sub":
        for r in e["eref"]:
            v = resolve(r, depth + 1)
            if v: return v
    return None

lex_by_key = {}   # (strong, aug letter or None) -> entry id
lex_root = {}     # entry id -> root
strong_map = {}   # kept for fallbacks
root_gloss = {}   # root -> (gloss, isverb)
for eid, e in entries.items():
    r = resolve(eid) or consonants(e["w"])
    if not r: continue
    lex_root[eid] = r
    if e["strong"] and e["strong"].isdigit():
        n = int(e["strong"])
        lex_by_key.setdefault((n, e["aug"]), eid)
        lex_by_key.setdefault((n, None), eid)
    if e["d"]:
        isv = e["pos"].startswith("V")
        cur = root_gloss.get(r)
        if cur is None or (isv and not cur[1]):
            root_gloss[r] = (e["d"], isv)

# ---------- text ----------
import json as _j
HE = _j.loads((HERE / "lemma_he.json").read_text(encoding="utf8")) if (HERE / "lemma_he.json").exists() else {}
EN_FIX = {"gez": "war"}      # the lexicon index gives "then" for לָחֶם (Judges 5:8, Strong 3901: battle)
lemmas, lem_idx, lem_eid = [["", "", ""]], {}, [None]
def find(num, letter):
    return lex_by_key.get((num, letter)) or lex_by_key.get((num, None))
def lid(eid):
    if eid not in lem_idx:
        e = entries.get(eid)
        lem_idx[eid] = len(lemmas)
        lemmas.append([e["w"], EN_FIX.get(eid, e["d"]), HE.get(eid, "")] if e else ["", "", ""])
        lem_eid.append(eid)
    return lem_idx[eid]
roots, root_idx = [], {}
def rid(r):
    if r not in root_idx:
        root_idx[r] = len(roots); roots.append(r)
    return root_idx[r]

SOF = "׃"
books_out = []; nwords = 0; nmiss = 0
breaks = {}   # "book.chapter.verse" (0-based) -> [[words before break, "P"|"S"]]
oshb = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"
for fn, name in BOOKS:
    tree = ET.parse(morph / "wlc" / f"{fn}.xml").getroot()
    chapters = []
    for ci, ch in enumerate(tree.iter(oshb + "chapter")):
        verses = []
        for vi, v in enumerate(ch.iter(oshb + "verse")):
            words = []
            for el in v:
                tag = el.tag.replace(oshb, "")
                if tag == "w":
                    text = el.text or ""
                    lemma = el.get("lemma", "")
                    parts = lemma.split("/")
                    last = parts[-1]
                    m = re.match(r"\d+", last)
                    segs = text.split("/")
                    li = 0
                    eid = None
                    if m:
                        lt = re.search(r"\d+\s*([a-z])", last)
                        eid = find(int(m.group()), lt.group(1) if lt else None)
                        if eid: li = lid(eid)
                        sidx = min(len(parts) - 1, len(segs) - 1)
                        sm = (lex_root[eid],) if eid else None
                    else:
                        sidx = 0; sm = None
                    if sm: r = sm[0]
                    else:
                        r = consonants(segs[min(sidx, len(segs)-1)]); nmiss += 1
                    words.append([text, rid(r), sidx, li]); nwords += 1
                elif tag == "seg" and el.get("type") in ("x-pe", "x-samekh"):
                    breaks.setdefault(f"{len(books_out)}.{ci}.{vi}", []).append(
                        [len(words), "P" if el.get("type") == "x-pe" else "S"])
                elif tag == "seg" and words:
                    t = el.text or ""
                    if el.get("type") in ("x-maqqef", "x-sof-pasuq", "x-paseq"):
                        words[-1][0] += t
            verses.append(" ".join(f"{t}|{r:x}|{s}|{l:x}" for t, r, s, l in words))
        chapters.append(verses)
    books_out.append({"n": name, "c": chapters})

root_list = []
for r in roots:
    g = root_gloss.get(r)
    root_list.append([r, g[0] if g else ""])

# the aliyot must cover each parsha exactly, one after the other
def _next(bi, c, v):          # the verse after (c, v), both 1-based
    cs = books_out[bi]["c"]
    return (c, v + 1) if v < len(cs[c - 1]) else (c + 1, 1)
for i, (n, bi, c, v) in enumerate(PARSHIYOT):
    end = None
    if i + 1 < len(PARSHIYOT) and PARSHIYOT[i + 1][1] == bi:
        nc, nv = PARSHIYOT[i + 1][2], PARSHIYOT[i + 1][3]
        end = (nc, nv)
    else:
        end = (len(books_out[bi]["c"]) + 1, 1)
    al = ALIYOT[i]; assert len(al) == 7, n
    pos = (c, v)
    for a in al:
        assert (a[0], a[1]) == pos, (n, a, pos)
        assert 1 <= a[3] <= len(books_out[bi]["c"][a[2] - 1]), (n, a)
        pos = _next(bi, a[2], a[3])
    assert pos == end, (n, pos, end)
import os
if os.environ.get("LEM_EXPORT"):
    _j.dump([[i, lem_eid[i], lemmas[i][0], entries[lem_eid[i]]["pos"], entries[lem_eid[i]]["strong"], lemmas[i][1]] for i in range(1, len(lemmas))],
            open(os.environ["LEM_EXPORT"], "w", encoding="utf8"), ensure_ascii=False)
MF = _j.loads((HERE / "mefarshim-index.json").read_text(encoding="utf8")) if (HERE / "mefarshim-index.json").exists() else []
data = {"mf": MF, "b": books_out, "r": root_list, "l": lemmas, "s": SECTIONS, "p": breaks,
        "pr": [[n, bi, c - 1, v - 1] for n, bi, c, v in PARSHIYOT],
        "al": [[[a[0] - 1, a[1] - 1, a[2] - 1, a[3] - 1] for a in al] for al in ALIYOT]}
dj = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
fontcss = "".join(
    '@font-face{font-family:"tf-%s";src:url(data:font/woff2;base64,%s) format("woff2")}\n'
    % (p.stem, base64.b64encode(p.read_bytes()).decode())
    for p in sorted((HERE / "fonts").glob("*.woff2")))
tpl = (HERE / "template.html").read_text(encoding="utf8")
import datetime
build = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
lic = [(n, (HERE / "fonts" / f).read_text(encoding="utf8", errors="replace")) for n, f in [
    ("Open Scriptures Hebrew Bible (CC BY 4.0)", "LICENSE-OSHB.md"),
    ("Culmus fonts: notice and special exception", "LICENSE-CULMUS.txt"),
    ("GNU General Public License v2 (Culmus fonts and the modified Stam fonts)", "GNU-GPL.txt"),
    ("Noto Serif, Noto Sans and Noto Rashi Hebrew: SIL Open Font License 1.1", "LICENSE-NOTO.txt")]]
html = tpl.replace("/*LICENSES*/", json.dumps(lic, ensure_ascii=False).replace("</", "<\\/")).replace("/*BUILD*/", build).replace("/*FONTS*/", fontcss).replace("/*DATA*/", dj)
out.write_text(html, encoding="utf8")
print(f"books={len(books_out)} verses={sum(len(c) for b in books_out for c in b['c'])} words={nwords} breaks={len(breaks)} roots={len(roots)} lemmas={len(lemmas)} fallback_roots={nmiss} size={len(html)/1e6:.1f}MB")
