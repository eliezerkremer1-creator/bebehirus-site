import pymupdf as f
B=6.83; W0,H0=438.85,608.93; W,H=425.2,595.28
src=f.open('src/old.pdf')
# remove the old folio numbers in the band
for pn in list(range(35,47))+[49,50,51,63,64,65]+list(range(69,75)):
    p=src[pn-1]
    r=f.Rect(58,536,92,557) if pn%2 else f.Rect(346,536,382,557)
    p.add_redact_annot(r, fill=None)
    p.apply_redactions(images=f.PDF_REDACT_IMAGE_NONE, graphics=f.PDF_REDACT_LINE_ART_NONE)
def col(pn):  # text column x-range (old coords)
    return (108, W0) if pn%2 else (0, 331)
def full(pn, name):
    out=f.open(); p=out.new_page(width=W,height=H)
    p.show_pdf_page(p.rect, src, pn-1, clip=f.Rect(B,B,W0-B,H0-B))
    out.save(f'orn/old/{name}.pdf')
def composed(pn, name, strips, ytop):
    out=f.open(); p=out.new_page(width=W,height=H)
    p.show_pdf_page(p.rect, src, pn-1, clip=f.Rect(B,B,W0-B,H0-B))
    x0,x1=col(pn)
    p.draw_rect(f.Rect(x0-B,0,x1-B,H), color=None, fill=(1,1,1))
    y=ytop
    for (a,b,gap) in strips:
        h=b-a
        p.show_pdf_page(f.Rect(x0-B,y-B,x1-B,y-B+h), src, pn-1, clip=f.Rect(x0,a,x1,b))
        y+=h+gap
    out.save(f'orn/old/{name}.pdf')
for pn in range(35,47): full(pn, f'm{pn}')
composed(49,'g49',[(444,560,0)],52)
full(50,'g50'); full(51,'g51')
for pn in (63,64,65): full(pn, f's{pn}')
full(69,'b69')
composed(70,'b70',[(48,183,8),(493,562,0)],48)
composed(71,'b71',[(50,383,0)],50)
for pn in (72,73,74): full(pn, f'b{pn}')
import glob
from PIL import Image
for n in ('g49','b70','b71','m35'):
    f.open(f'orn/old/{n}.pdf')[0].get_pixmap(dpi=45).save(f'/tmp/{n}.png')
ims=[Image.open(f'/tmp/{n}.png') for n in ('g49','b70','b71','m35')]
s=Image.new('RGB',(sum(i.width for i in ims)+30,ims[0].height),'gray'); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width+10
s.save('/tmp/oldc.png')
