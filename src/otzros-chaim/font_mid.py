# גופן לציטוטים: Keter YG Medium מעובה מעט (כהה יותר, אבל פחות מכותרת)
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
import pathops,sys
W=float(sys.argv[1]) if len(sys.argv)>1 else 22   # רוחב הקו הנוסף, ביחידות של 1000 ל-em
f=TTFont('fonts/KeterYG-Medium.ttf'); gs=f.getGlyphSet(); g=f['glyf']; u=f['head'].unitsPerEm; new={}
for n in f.getGlyphOrder():
    if g[n].numberOfContours==0: continue
    p=pathops.Path(); gs[n].draw(p.getPen(glyphSet=gs)); s=pathops.Path(p); s.stroke(W*u/1000,pathops.LineCap.BUTT_CAP,pathops.LineJoin.MITER_JOIN,3)
    r=pathops.op(p,s,pathops.PathOp.UNION); tp=TTGlyphPen(None); r.draw(Cu2QuPen(tp,u/1000,reverse_direction=False)); new[n]=tp.glyph()
for n,x in new.items(): g[n]=x; x.recalcBounds(g); f['hmtx'][n]=(f['hmtx'][n][0],x.xMin)
for r in f['name'].names:
    if r.nameID in(1,4,16): r.string='Keter YG Quote'
    if r.nameID==6: r.string='KeterYG-Quote'
for t in ('fpgm','prep','cvt ','hdmx','LTSH','VDMX'):
    if t in f: del f[t]
f.save('fonts/KeterYG-Quote.ttf'); print(len(new),'glyphs')
