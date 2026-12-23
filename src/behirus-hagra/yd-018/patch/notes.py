# מחליף/מוחק שורת הערה מתחת למקור ומזיז את מה שמתחתיה
import fitz
from snip import render
NCSS="#w p{margin:0;font-family:Frank,David;font-weight:400;font-size:10.6pt;line-height:17pt;color:#6a5a48;text-align:justify;text-align-last:right}"
def glyph_box(pdf):
    p=fitz.open(pdf)[0]; bb=[c['bbox'] for b in p.get_text('rawdict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] for c in s['chars'] if c['c'].strip()]
    return min(b[1] for b in bb), max(b[3] for b in bb), max(b[2] for b in bb)
def patch(doc_path, pno, first_y0, last_y1, next_y0, new_text, out_path, right_x=544.3, tag='n', n_old_lines=1):
    src=fitz.open(doc_path); sp=src[pno]; W,H=sp.rect.width,sp.rect.height
    out=fitz.open(); pg=out.new_page(width=W,height=H)
    top=first_y0-1.5; cut=last_y1+(next_y0-last_y1)/2
    pg.show_pdf_page(fitz.Rect(0,0,W,top),src,pno,clip=fitz.Rect(0,0,W,top))
    pg.show_pdf_page(fitz.Rect(0,top,W,cut),src,pno,clip=fitz.Rect(0,top,W,cut))
    pg.draw_rect(fitz.Rect(36,top,549.6,cut),color=None,fill=(1,1,1))
    if new_text is None:
        delta=next_y0-first_y0
    else:
        f=f'{tag}{pno}_{int(first_y0)}.pdf'
        render('<p>'+new_text+'</p>',502,f,NCSS)
        y0,y1,x1=glyph_box(f); s=fitz.open(f)
        dx=right_x-x1; dy=(first_y0-0.6)-y0
        pg.show_pdf_page(fitz.Rect(dx,dy,dx+s[0].rect.width,dy+s[0].rect.height),s,0)
        p0=fitz.open(f)[0]
        ys=sorted(set(round(l['bbox'][1]) for b in p0.get_text('dict')['blocks'] for l in b.get('lines',[])))
        n_new=len([y for i,y in enumerate(ys) if i==0 or y-ys[i-1]>6])
        delta=(n_old_lines-n_new)*16.0
    pg.show_pdf_page(fitz.Rect(0,cut-delta,W,H-delta),src,pno,clip=fitz.Rect(0,cut,W,H))
    out.save(out_path); return delta
