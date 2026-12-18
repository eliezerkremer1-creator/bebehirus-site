#!/usr/bin/env python3
"""Builds simple.woff2: Culmus "Simple CLM" (Medium) with the cantillation marks (ta'amim) it lacks.

Simple CLM has the vowel signs but empty glyphs for the ta'amim. Here the ta'am shapes are taken from Culmus "Keter YG"
and every mark (the font's own vowels and the added ta'amim) is attached to each letter by new GPOS rules:
an 'above' mark sits just over the letter, a 'below' mark just under it, the dagesh inside it; marks on the same side stack.

Usage: python3 make_simple.py <culmus-dir> <out-dir>      (needs fontTools + brotli)
Culmus fonts: GNU GPL v2 with the font-embedding exception (see LICENSE-CULMUS.txt).
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools import subset

culmus, outdir = Path(sys.argv[1]), Path(sys.argv[2])
MARKS = [c for c in range(0x591, 0x5C8) if c not in (0x5BE, 0x5C0, 0x5C3, 0x5C6)]
LETTERS = range(0x5D0, 0x5EB)
GAP = 70
kt = TTFont(culmus / "KeterYG-Medium.ttf"); kgs = kt.getGlyphSet(); kcm = kt.getBestCmap()
st = TTFont(culmus / "SimpleCLM-Medium.ttf"); sgs = st.getGlyphSet(); scm = st.getBestCmap()

def bounds(gs, n):
    bp = BoundsPen(gs); gs[n].draw(bp); return bp.bounds

cls = {}   # mark glyph -> (side, bounds)
for cp in MARKS:
    sname = scm[cp]; b = bounds(sgs, sname)
    if b is None:                                   # empty in Simple: take Keter's shape
        kname = kcm[cp]
        pen = TTGlyphPen(None); kgs[kname].draw(TransformPen(pen, (1, 0, 0, 1, 0, 0)))
        st["glyf"][sname] = pen.glyph()
        kb = bounds(kgs, kname); st["hmtx"][sname] = (0, int(kb[0]) if kb else 0)
        b = kb
    if not b: continue
    side = "above" if b[1] > 900 else "below" if b[3] < 0 else "mid"
    cls[sname] = (side, b)

letters = []
for cp in LETTERS:
    if cp in scm:
        n = scm[cp]; b = bounds(sgs, n)
        if b: letters.append((n, b))

fea = ["languagesystem DFLT dflt;\nlanguagesystem hebr dflt;"]
for n, (side, b) in cls.items():
    ax = round((b[0] + b[2]) / 2)
    ay = round(b[1]) if side == "above" else round(b[3]) if side == "below" else round((b[1] + b[3]) / 2)
    fea.append(f"markClass {n} <anchor {ax} {ay}> @{side.upper()};")
for side in ("above", "below", "mid"):
    fea.append(f"lookup M_{side} {{")
    for n, (x0, y0, x1, y1) in letters:
        cx = round((x0 + x1) / 2)
        y = round(y1 + GAP) if side == "above" else round(y0 - GAP) if side == "below" else round((max(y0, 0) + min(y1, 1100)) / 2)
        fea.append(f"  pos base {n} <anchor {cx} {y}> mark @{side.upper()};")
    fea.append(f"}} M_{side};")
fea.append("feature mark { lookup M_above; lookup M_below; lookup M_mid; } mark;")
fea.append("lookup K_above {")
for n, (side, b) in cls.items():
    if side == "above": fea.append(f"  pos mark {n} <anchor {round((b[0]+b[2])/2)} {round(b[3]+40)}> mark @ABOVE;")
fea.append("} K_above;\nlookup K_below {")
for n, (side, b) in cls.items():
    if side == "below": fea.append(f"  pos mark {n} <anchor {round((b[0]+b[2])/2)} {round(b[1]-40)}> mark @BELOW;")
fea.append("} K_below;\nfeature mkmk { lookup K_above; lookup K_below; } mkmk;")
base_all = " ".join(g for g in st.getGlyphOrder() if g not in cls and g != ".notdef")
fea.insert(1, f"table GDEF {{ GlyphClassDef [{base_all}], , [{' '.join(cls)}], ; }} GDEF;")
for t in ("GPOS", "GDEF"):
    if t in st: del st[t]
addOpenTypeFeaturesFromString(st, "\n".join(fea))

tmp = outdir / "simple.ttf"; st.save(tmp)
opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]; opts.notdef_outline = True
f = subset.load_font(str(tmp), opts); s = subset.Subsetter(opts)
s.populate(unicodes=[0x20, 0xA0, *range(0x590, 0x600), *range(0x200C, 0x2010), *range(0xFB1D, 0xFB50)])
s.subset(f); subset.save_font(f, str(outdir / "simple.woff2"), opts); tmp.unlink()
print("simple.woff2", (outdir / "simple.woff2").stat().st_size, "bytes;", len(letters), "letters,", len(cls), "marks")
