import fitz
from compose import *
src=fitz.open(OLD); W,H=src[8].rect.width,src[8].rect.height
out=fitz.open(); pg=out.new_page(width=W,height=H)
top=118.0
pg.show_pdf_page(fitz.Rect(0,0,W,top),src,8,clip=fitz.Rect(0,0,W,top))
sn=fitz.open('g9_new.pdf'); sh=sn[0].rect.height
y0=121.2-first_text_y('g9_new.pdf')
pg.show_pdf_page(fitz.Rect(42,y0,42+sn[0].rect.width,y0+sh),sn,0)
delta=last_text_y1('g9_new.pdf')-last_text_y1('g9_old.pdf')
cut=230.2
pg.draw_rect(fitz.Rect(549.5,98.2,552.5,cut+delta),color=None,fill=(0.1216,0.3059,0.3725))
pg.show_pdf_page(fitz.Rect(0,cut+delta,W,H),src,8,clip=fitz.Rect(0,cut,W,H-delta))
out.save('page9.pdf'); print('delta',delta)
