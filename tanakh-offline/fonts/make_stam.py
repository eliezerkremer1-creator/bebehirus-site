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

def raster(gs, name, bounds, scale=0.2, pad=40):
    """The letter as a black/white picture (1 pixel = 1/scale font units); returns (array, x_of_column_0, y_of_row_0)."""
    import numpy as np
    from PIL import Image, ImageDraw
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    x0, y0, x1, y1 = bounds
    W, H = int((x1 - x0 + 2 * pad) * scale) + 1, int((y1 - y0 + 2 * pad) * scale) + 1
    px = lambda x, y: ((x - x0 + pad) * scale, (y1 + pad - y) * scale)
    rec = DecomposingRecordingPen(gs); gs[name].draw(rec)
    contours, cur, last = [], [], None
    for op, args in rec.value:
        if op == "moveTo": cur = [args[0]]; last = args[0]
        elif op == "lineTo": cur.append(args[0]); last = args[0]
        elif op == "qCurveTo":
            pts = list(args)
            if pts[-1] is None: pts = pts[:-1] + [cur[0]]
            offs, end = pts[:-1], pts[-1]
            for i, o in enumerate(offs):
                nxt = end if i == len(offs) - 1 else ((o[0] + offs[i + 1][0]) / 2, (o[1] + offs[i + 1][1]) / 2)
                for t in (0.25, 0.5, 0.75, 1):
                    cur.append(((1 - t) ** 2 * last[0] + 2 * (1 - t) * t * o[0] + t * t * nxt[0], (1 - t) ** 2 * last[1] + 2 * (1 - t) * t * o[1] + t * t * nxt[1]))
                last = nxt
        elif op in ("closePath", "endPath"): contours.append(cur); cur = []
    area = lambda c: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:] + c[:1])) / 2
    contours = [c for c in contours if len(c) > 2]
    img = Image.new("L", (W, H), 0); d = ImageDraw.Draw(img)
    outer_sign = 1 if area(max(contours, key=lambda c: abs(area(c)))) > 0 else -1
    for c in sorted(contours, key=lambda c: -abs(area(c))):
        d.polygon([px(*p) for p in c], fill=255 if area(c) * outer_sign > 0 else 0)
    return np.array(img) > 127, x0 - pad, y1 + pad, scale

DAGESH_CLEAR = 135    # smallest gap (font units) between the dot's centre and the letter; lower = the dot sits closer

def dagesh_spot(gs, name, bounds, dot_w):
    """Where a dagesh goes: the middle of the open space inside the letter; for a thin letter (vav, yud...) just left of its stem."""
    import numpy as np
    from scipy.ndimage import distance_transform_edt
    ink, ox, oy, sc = raster(gs, name, bounds)
    H, W = ink.shape
    x0, y0, x1, y1 = bounds
    body_top = min(y1, 1150)
    to_px = lambda x, y: (int((x - ox) * sc), int((oy - y) * sc))
    if x1 - x0 < 560:                       # thin letter: the dot goes beside the stem, at mid height
        ymid = (max(y0, 0) + body_top) / 2
        _, row = to_px(x0, ymid)
        cols = np.where(ink[row])[0]
        left = ox + cols.min() / sc if len(cols) else x0
        return round(left - 40 - dot_w / 2), round(ymid)
    walls = ink.copy()                                               # the baseline and the letter's own side edges count as walls,
    ix0, iy_floor = to_px(x0, max(y0, 0)); ix1, _ = to_px(x1, 0)      # so an open-bottomed letter (dalet, resh) gets its dot in the middle of the room
    walls[:, :max(ix0, 0) + 2] = True; walls[:, min(ix1, W) - 2:] = True; walls[min(iy_floor, H):, :] = True
    dist = distance_transform_edt(~walls) / sc                       # distance to the nearest ink or wall, in font units
    best, bp = -1, None
    cands = []
    for yy in range(0, H, 2):
        y = oy - yy / sc
        if y < max(y0, 0) + 80 or y > body_top - 80: continue
        for xx in range(0, W, 2):
            x = ox + xx / sc
            if x < x0 + 80 or x > x1 - 80 or ink[yy, xx]: continue
            above = ink[max(0, yy - int(900 * sc)):yy, xx].any()        # there is ink above (a bar roof) ...
            side = ink[yy, :xx].any() or ink[yy, xx:].any()             # ... and ink to a side
            if not (above and side): continue
            cands.append((dist[yy, xx], x, y))
            if dist[yy, xx] > best: best, bp = dist[yy, xx], (x, y)
    if cands:                                                        # not the very middle of the room, but the spot with just enough
        cy, cx = np.argwhere(ink).mean(axis=0)                       # clearance that lies closest to the letter's body
        cx, cy = ox + cx / sc, oy - cy / sc
        need = min(best, DAGESH_CLEAR)
        bp = min(((x - cx) ** 2 + (y - cy) ** 2, (x, y)) for d, x, y in cands if d >= need)[1]
    return (round(bp[0]), round(bp[1])) if bp else (round((x0 + x1) / 2), round((max(y0, 0) + body_top) / 2))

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
            else:                                                            # dagesh: where there is room inside this very letter
                cx, cy = dagesh_spot(sgs, n, (x0, y0, x1, y1), 182)
                y = round(cy - MID_REF)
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
