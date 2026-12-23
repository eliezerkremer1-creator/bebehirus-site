# עמוד 8: "(המשך הדיבור לעיל)" -> "(המשך בעמוד הבא)"
import fitz
from snip import render
from compose import *
CSS="#w p{margin:0;font-family:Frank,David;font-weight:500;font-size:12.59pt;line-height:20.6pt;text-align:left;white-space:nowrap}"
render('<p>(המשך בעמוד הבא)</p>',120,'s8.pdf',CSS)
s=fitz.open('s8.pdf'); sp=s[0]
xs=[q['bbox'] for b in sp.get_text('dict')['blocks'] for l in b.get('lines',[]) for q in l['spans'] if q['text'].strip()]
x1=max(r[2] for r in xs); y0=min(r[1] for r in xs if r[3]-r[1]>10)
src=fitz.open(OLD)
out=fitz.open(); out.insert_pdf(src,from_page=7,to_page=7); pg=out[0]
pg.draw_rect(fitz.Rect(42.5,140.5,145.0,157.5),color=None,fill=(1,1,1))
dx=143.6-x1; dy=141.8-y0
pg.show_pdf_page(fitz.Rect(dx,dy,dx+sp.rect.width,dy+sp.rect.height),s,0)
out.save('page8.pdf')
