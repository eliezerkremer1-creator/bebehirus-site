#!/usr/bin/env python3
"""Moves the wide cantillation marks that hang under a letter (etnachta, atnach hafukh, yerah ben yomo, merkha kefula)
a little to the side when the same letter also has a vowel below it (tzere, hiriq, segol...), so the vowel stays visible.
The fonts draw both in the same spot, which hides the two dots of a tzere.

Adds one GPOS lookup to each font (the font's own rules stay).  Usage: python3 fix_marks.py <fonts-dir> [font stem ...]
Needs fontTools + brotli.   The Culmus fonts: GNU GPL v2 with the font exception; Noto: SIL OFL 1.1.
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

DX = {"noto": 0.26, "notosans": 0.26, "rashi": 0.26, "frank": 0.26, "keter": 0.26, "nachlieli": 0.26, "shofar": 0.26}   # shift, as a fraction of the em
WIDE = [0x591, 0x5A2, 0x5AA, 0x5A6]
VOWELS_BELOW = [0x5B0, 0x5B1, 0x5B2, 0x5B3, 0x5B4, 0x5B5, 0x5B6, 0x5B7, 0x5B8, 0x5BB, 0x5C7]
BETWEEN = [0x5BC, 0x5C1, 0x5C2, 0x5BF, 0x5BD]

def patch(path, dx_frac):
    f = TTFont(path); cm = f.getBestCmap(); upm = f["head"].unitsPerEm
    g = lambda cps: " ".join(cm[c] for c in cps if c in cm)
    dx = -round(dx_frac * upm)
    fea = f"""
@VB = [{g(VOWELS_BELOW)}];
@MID = [{g(BETWEEN)}];
@WT = [{g(WIDE)}];
lookup SHIFT {{ pos @WT <{dx} 0 0 0>; }} SHIFT;
lookup SIDE {{
  pos @VB @WT' lookup SHIFT;
  pos @VB @MID @WT' lookup SHIFT;
  pos @VB @MID @MID @WT' lookup SHIFT;
  pos @VB @MID @MID @MID @WT' lookup SHIFT;
}} SIDE;
feature mkmk {{ lookup SIDE; }} mkmk;
"""
    tmp = TTFont(path)
    if "GPOS" in tmp: del tmp["GPOS"]
    addOpenTypeFeaturesFromString(tmp, "languagesystem DFLT dflt;\nlanguagesystem hebr dflt;\n" + fea, tables=["GPOS"])
    new = tmp["GPOS"].table
    if "GPOS" not in f: raise SystemExit(path.name + ": no GPOS")
    old = f["GPOS"].table
    off = len(old.LookupList.Lookup)
    for lk in new.LookupList.Lookup:
        for st in lk.SubTable:
            for rec in getattr(st, "PosLookupRecord", []) or []: rec.LookupListIndex += off
            for attr in ("PosRuleSet", "PosClassSet"): pass
        old.LookupList.Lookup.append(lk)
    old.LookupList.LookupCount = len(old.LookupList.Lookup)
    side = [i for i, lk in enumerate(new.LookupList.Lookup) if lk.LookupType == 8][0] + off
    done = False
    for tag in ("mkmk", "mark"):
        for fr in old.FeatureList.FeatureRecord:
            if fr.FeatureTag == tag and side not in fr.Feature.LookupListIndex:
                fr.Feature.LookupListIndex.append(side); fr.Feature.LookupCount = len(fr.Feature.LookupListIndex); done = True
        if done: break
    f.flavor = "woff2"; f.save(path)
    print(path.name, "ok, shift", dx, "of", upm)

d = Path(sys.argv[1]); stems = sys.argv[2:] or list(DX)
for s in stems: patch(d / (s + ".woff2"), DX[s])
