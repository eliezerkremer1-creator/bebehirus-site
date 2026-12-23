# עמוד 47: באר הגולה אות ל"ד – שו"ת הרשב"א סימן תקצ"ד במקום תרי"ט
import fitz
from snip import render
from compose import *
def spans(pdf):
    p=fitz.open(pdf)[0]
    return [c['bbox'] for b in p.get_text('rawdict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] for c in s['chars'] if c['c'].strip()]
def place(pg, pdf, right_x, top_y):
    s=fitz.open(pdf); bb=spans(pdf)
    x1=max(b[2] for b in bb); y0=min(b[1] for b in bb)
    dx=right_x-x1; dy=top_y-y0
    pg.show_pdf_page(fitz.Rect(dx,dy,dx+s[0].rect.width,dy+s[0].rect.height),s,0)
src=fitz.open(OLD); p=src[46]
out=fitz.open(); out.insert_pdf(src,from_page=46,to_page=46); pg=out[0]
def tops(col,y0,y1,heb=False):
    return [c['bbox'][1] for b in p.get_text('rawdict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] for c in s['chars']
            if s['color']==col and c['c'].strip() and y0<c['bbox'][1]<y1 and (not heb or '\u05d0'<=c['c']<='\u05ea')]
render('<p>שו"ת הרשב"א חלק א\' סימן תקצ"ד</p>',300,'t47.pdf',"#w p{margin:0;font-family:Frank,'Liberation Serif';font-weight:700;font-size:11.4pt;color:#2f6b4f;text-align:left;white-space:nowrap}")
T=tops(0x2f6b4f,222,238); pg.draw_rect(fitz.Rect(372,221.5,527.5,238),color=None,fill=(1,1,1)); place(pg,'t47.pdf',527.0,min(T))
render('<p>וכעין זה בסימן תרי"ט.</p>',300,'n47.pdf',"#w p{margin:0;font-family:David;font-weight:400;font-size:10.6pt;color:#6a5a48;text-align:left;white-space:nowrap}")
N=tops(0x6a5a48,238,254); pg.draw_rect(fitz.Rect(290,239.5,546.5,253.5),color=None,fill=(1,1,1)); place(pg,'n47.pdf',544.3,min(N))
txt=open('r594.txt',encoding='utf8').read().strip()
render('<p>'+txt+'</p>',503.7,'b47.pdf',"#w p{margin:0;font-family:David;font-weight:400;font-size:12.19pt;line-height:18.6pt;color:#1d1a16;text-align:justify}")
Bt=tops(0x1d1a16,253,262,True)
pg.draw_rect(fitz.Rect(38,253.5,553,606),color=None,fill=(1,1,1))
s=fitz.open('b47.pdf'); bb=spans('b47.pdf')
y0=min(b[1] for b in bb if b[3]-b[1]>8); dx=42.3; dy=min(Bt)-y0
pg.show_pdf_page(fitz.Rect(dx,dy,dx+s[0].rect.width,dy+s[0].rect.height),s,0)
bottom=dy+max(b[3] for b in bb)+3
pg.draw_rect(fitz.Rect(550.3,220.5,552.5,bottom),color=None,fill=(0.7255,0.5451,0.2902))
out.save('page47.pdf')
