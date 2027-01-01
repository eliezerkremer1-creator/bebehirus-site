# -*- coding: utf-8 -*-
# גופן כתר (KeterYG-Bold): כשיש ניקוד תחת ע' הגופן מחליף ל-ayinalt, שרווחו השמאלי גדול (218 מול 84), והע' נראית רחוקה מהמילה ("עֲ שָׂרָה").
# מקרבים את ayinalt ב-3/4 מן ההפרש (הזזת הצורה, רוחב ההתקדמות ועוגני הניקוד). המקור נשמר כ-.orig.
from fontTools.ttLib import TTFont
import os, shutil, sys
fn = sys.argv[1]
if not os.path.exists(fn + '.orig'): shutil.copy(fn, fn + '.orig')
f = TTFont(fn + '.orig'); hm = f['hmtx']; a0 = hm['ayin']; a1 = hm['ayinalt']; D = (a1[1] - a0[1]) * 3 // 4
g = f['glyf']['ayinalt']; g.coordinates.translate((-D, 0)); g.recalcBounds(f['glyf']); hm['ayinalt'] = (a1[0] - D, a1[1] - D)
for l in f['GPOS'].table.LookupList.Lookup:
    for st in l.SubTable:
        if type(st).__name__ == 'MarkBasePos' and 'ayinalt' in st.BaseCoverage.glyphs:
            for an in st.BaseArray.BaseRecord[st.BaseCoverage.glyphs.index('ayinalt')].BaseAnchor:
                if an: an.XCoordinate -= D
f.save(fn)
