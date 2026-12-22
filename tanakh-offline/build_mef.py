#!/usr/bin/env python3
"""Builds the commentary files (mefarshim/<key>.js) that sit next to tanakh.html.
Usage: build_mef.py <dir with the Sefaria export json files> <output dir>
Only versions marked Public Domain or CC0 by Sefaria are used (see fetch report)."""
import json, re, sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
BOOKS = "Genesis,Exodus,Leviticus,Numbers,Deuteronomy,Joshua,Judges,I Samuel,II Samuel,I Kings,II Kings,Isaiah,Jeremiah,Ezekiel,Hosea,Joel,Amos,Obadiah,Jonah,Micah,Nahum,Habakkuk,Zephaniah,Haggai,Zechariah,Malachi,Psalms,Proverbs,Job,Song of Songs,Ruth,Lamentations,Ecclesiastes,Esther,Daniel,Ezra,Nehemiah,I Chronicles,II Chronicles".split(",")
COMS = [("rashi", "Rashi", "רש״י"), ("ibnezra", "Ibn Ezra", "אבן עזרא"), ("ramban", "Ramban", "רמב״ן"),
        ("sforno", "Sforno", "ספורנו"), ("rashbam", "Rashbam", "רשב״ם"), ("radak", "Radak", "רד״ק"),
        ("mdavid", "Metzudat David", "מצודת דוד"), ("mzion", "Metzudat Zion", "מצודת ציון")]
def clean(t):
    t = re.sub(r'<sup[^>]*>.*?</sup>', '', t, flags=re.S)
    t = re.sub(r'<i class="footnote"[^>]*>.*?</i>', '', t, flags=re.S)
    t = re.sub(r'<(?!/?b>)[^>]*>', ' ', t)            # keep only <b>, the dibur hamatchil
    t = t.replace('&nbsp;', ' ').replace('&thinsp;', ' ')
    return re.sub(r'\s+', ' ', t).strip()
def flat(x):
    if isinstance(x, str): return [x] if x.strip() else []
    r = []
    for y in x or []: r += flat(y)
    return r
def remap(bi, c, v):          # Sefaria (c, v) 0-based -> the program's numbering
    if bi == 1 and c == 19: return (c, v) if v < 13 else (c, v + 3)
    if bi == 4 and c == 4: return (c, v) if v < 17 else (c, v + 3)
    return (c, v)
REP = {}
for line in (Path(__file__).parent / "mefarshim-sources.tsv").read_text(encoding="utf8").splitlines():
    p = line.split("\t")
    if len(p) >= 4 and p[1] == "OK": REP[p[0]] = (p[2], p[3])
index = []
for key, en, he in COMS:
    data = {}; lic = set(); n = 0
    for bi, b in enumerate(BOOKS):
        f = src / f"{en} on {b}.json".replace(" ", "_")
        if not f.exists(): continue
        d = json.loads(f.read_text(encoding="utf8"))
        vt, li = REP[f"{en} on {b}"]            # the licence as Sefaria's live API listed it when fetched
        assert d["versionTitle"] == vt and li.lower() in ("public domain", "cc0"), (f, vt, li)
        t = d["text"]
        if isinstance(t, dict): t = t.get("") or t.get("default") or []
        book = {}
        for c, ch in enumerate(t):
            for v, vs in enumerate(ch or []):
                cm = [clean(x) for x in flat(vs)]; cm = [x for x in cm if x]
                for x in cm:
                    c2, v2 = remap(bi, c, v)
                    if (bi, c, v) in ((1, 19, 12), (4, 4, 16)):      # one verse there, four here: place by the opening words
                        head = re.sub(r"[^א-ת ]", "", x[:60])
                        v2 += next((i for i, w in enumerate(["תרצח", "תנאף", "תגנב", "תענה"]) if w in head.replace("ו", "")), 0)
                    book.setdefault(f"{c2}.{v2}", []).append(x); n += 1
        if book: data[bi] = book; lic.add(f'{b}: {d["versionTitle"]} ({li})')
    js = "MEF_LOADED(%s,%s);" % (json.dumps(key), json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    (out / f"{key}.js").write_text(js, encoding="utf8")
    index.append({"k": key, "n": he, "b": sorted(data)})
    (out / f"{key}.sources.txt").write_text(f"{en} ({he}), from Sefaria.org\n" + "\n".join(sorted(lic)) + "\n", encoding="utf8")
    print(key, len(data), "books", n, "comments", round(len(js.encode()) / 1e6, 1), "MB")
print(json.dumps(index, ensure_ascii=False, separators=(",", ":")))
(out / "index.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
