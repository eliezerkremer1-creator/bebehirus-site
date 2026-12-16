#!/usr/bin/env python3
"""Builds stama.woff2 / stams.woff2: the Culmus Stam (Sefer Torah) letters *with* nikud and ta'amim.

The Culmus Stam fonts have empty glyphs for every vowel and cantillation mark (like a real scroll).
Here the mark shapes are taken from Culmus "Keter YG", and new GPOS rules put them on the Stam letters:
each mark is attached to the middle of the letter, lifted or lowered for tall letters and descenders,
and marks that share a side stack on each other.

Usage: python3 make_stam.py <culmus-dir> <out-dir>      (needs fontTools + brotli)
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
MS = 1.3                                              # the marks are drawn this much bigger than in Keter, to suit the large Stam letters
# Where Keter's marks sit in their own coordinates (they are drawn for a letter whose top is ~1140, bottom ~ -60 and middle ~520):
ABOVE_REF, BELOW_REF, MID_REF = 1222 * MS, -169 * MS, 520 * MS   # lowest point of an above mark / highest point of a below mark / middle of the dagesh
GAP_ABOVE, GAP_BELOW = 90, 100                                   # wanted clear space between a letter and its mark (font units, 2048 per em)

CENTRED = set(range(0x5B0, 0x5B9)) | {0x5BB, 0x5C7}   # vowels: centred on their own shape (Keter draws some, e.g. hiriq and sheva, off to one side)

def band_center(font, name, lo, hi, fallback):
    """Horizontal middle of the ink between heights lo..hi of a letter (so a mark goes under the part of the letter that is really there)."""
    coords = font["glyf"][name].getCoordinates(font["glyf"])[0]
    xs = [x for x, y in coords if lo <= y <= hi]
    return round((min(xs) + max(xs)) / 2) if xs else fallback

def centroid_x(gs, name):
    from fontTools.pens.statisticsPen import StatisticsPen
    sp = StatisticsPen(glyphset=gs); gs[name].draw(sp); return sp.meanX

def make(src_name, out_name):
    kt = TTFont(culmus / "KeterYG-Medium.ttf"); kgs = kt.getGlyphSet(); kcm = kt.getBestCmap()
    st = TTFont(culmus / src_name); sgs = st.getGlyphSet(); scm = st.getBestCmap()
    for t in ("GPOS", "GDEF", "GSUB"):
        if t in st: del st[t]

    # 1. copy the mark shapes from Keter into the (empty) Stam mark glyphs
    cls = {}   # glyph name -> ("above" | "below" | "mid", its bounds, its attachment x)
    for cp in MARKS:
        kname, sname = kcm[cp], scm[cp]
        pen = TTGlyphPen(None); kgs[kname].draw(TransformPen(pen, (MS, 0, 0, MS, 0, 0)))
        g = pen.glyph(); st["glyf"][sname] = g
        bp = BoundsPen(kgs); kgs[kname].draw(bp); b = tuple(v * MS for v in bp.bounds) if bp.bounds else None
        st["hmtx"][sname] = (0, int(b[0]) if b else 0)
        if not b: continue
        if b[1] > 1000: side = "above"
        elif b[3] < 0: side = "below"
        else: side = "mid"
        ax = round((b[0] + b[2]) / 2) if cp in CENTRED else 0   # where the mark is held when it is attached
        cls[sname] = (side, b, ax)

    # 2. the positioning rules
    fea = []
    for side in ("above", "below", "mid"):
        for n, (s, b, ax) in cls.items():
            if s == side: fea.append(f"markClass {n} <anchor {ax} 0> @{side.upper()};")
    letters = []
    for cp in LETTERS:
        if cp in scm:
            n = scm[cp]; bp = BoundsPen(sgs); sgs[n].draw(bp)
            if bp.bounds: letters.append((n, bp.bounds))
    for side in ("above", "below", "mid"):
        fea.append(f"lookup M_{side} {{")
        for n, (x0, y0, x1, y1) in letters:
            band = max(300, (y1 - y0) * 0.3)                              # the lowest / highest third of the letter
            cx_mid = round((x0 + x1) / 2)
            if n == scm[0x5D9]: cx = round(centroid_x(sgs, n))              # yud: under the body, not under its thin tail
            else:
                cx = {"above": band_center(st, n, y1 - band, y1, cx_mid), "below": band_center(st, n, y0, y0 + band, cx_mid)}.get(side, cx_mid)
                cx = round((cx + cx_mid) / 2) if side != "mid" else cx_mid
            if side == "above": y = round(y1 + GAP_ABOVE - ABOVE_REF)      # hug the top of this very letter (low letters like yud too)
            elif side == "below": y = round(y0 - GAP_BELOW - BELOW_REF)    # hug the bottom of this very letter
            else: y = round((min(y1, 1150) + max(y0, 0)) / 2 - MID_REF)
            fea.append(f"  pos base {n} <anchor {cx} {y}> mark @{side.upper()};")
        fea.append(f"}} M_{side};")
    fea.append("feature mark { lookup M_above; lookup M_below; lookup M_mid; } mark;")
    # marks that share a side stack on each other
    fea.append("lookup K_above {")
    for n, (s, b, ax) in cls.items():
        if s == "above": fea.append(f"  pos mark {n} <anchor {round((b[0] + b[2]) / 2)} {round(b[3] + 50 - ABOVE_REF)}> mark @ABOVE;")
    fea.append("} K_above;\nlookup K_below {")
    for n, (s, b, ax) in cls.items():
        if s == "below": fea.append(f"  pos mark {n} <anchor {round((b[0] + b[2]) / 2)} {round(b[1] - 50 - BELOW_REF)}> mark @BELOW;")
    fea.append("} K_below;\nfeature mkmk { lookup K_above; lookup K_below; } mkmk;")
    marks_all = " ".join(cls)
    base_all = " ".join(g for g in st.getGlyphOrder() if g not in cls and g != ".notdef")
    fea.insert(0, "languagesystem DFLT dflt;\nlanguagesystem hebr dflt;")   # without 'hebr' the shaper ignores these rules for Hebrew text
    fea.insert(1, f"table GDEF {{ GlyphClassDef [{base_all}], , [{marks_all}], ; }} GDEF;")
    addOpenTypeFeaturesFromString(st, "\n".join(fea))

    # 3. keep only what a page needs: Hebrew + space + punctuation
    tmp = outdir / (out_name + ".ttf"); st.save(tmp)
    opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]; opts.notdef_outline = True
    f = subset.load_font(str(tmp), opts)
    s = subset.Subsetter(opts)
    s.populate(unicodes=[0x20, 0xA0, *range(0x590, 0x600), *range(0x200C, 0x2010), *range(0xFB1D, 0xFB50)])
    s.subset(f); subset.save_font(f, str(outdir / (out_name + ".woff2")), opts)
    tmp.unlink()
    print(out_name, (outdir / (out_name + ".woff2")).stat().st_size, "bytes;", len(letters), "letters,", len(cls), "marks")

make("StamAshkenazCLM.ttf", "stama")
make("StamSefaradCLM.ttf", "stams")
