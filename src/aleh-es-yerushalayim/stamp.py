#!/usr/bin/env python3
import pymupdf as fitz, sys
sys.path.insert(0,'/home/claude/aleh')
TEX='/home/claude/aleh/tex/'; ORN='/home/claude/aleh/orn/'
src = sys.argv[1] if len(sys.argv)>1 else TEX+'main.pdf'
dst = sys.argv[2] if len(sys.argv)>2 else TEX+'final.pdf'
doc = fitz.open(src)
info = {}
for ln in open(TEX+'main.pinfo'):
    p = ln.split()
    if len(p) >= 4: info[int(p[0])] = (p[1]=='1', p[2]=='1', p[3])
band = fitz.open(ORN+'band.pdf'); bandm = fitz.open(ORN+'band_m.pdf'); cover = fitz.open(ORN+'sectioncover.pdf'); t1 = fitz.open(ORN+'t1.pdf'); t2 = fitz.open(ORN+'t2.pdf')
FONT='/usr/share/fonts/truetype/culmus-fancy/TaameyFrankCLM-Medium.ttf'
H1='אבגדהוזחט'; H10='יכלמנסעפצ'; H100=['','ק','ר','ש','ת','תק','תר','תש','תת','תתק']
def heb(n):
    h,t,u=n//100,(n//10)%10,n%10
    s=H100[h]
    if t==1 and u in (5,6): s+='ט'+('ו' if u==5 else 'ז')
    else:
        if t: s+=H10[t-1]
        if u: s+=H1[u-1]
    return s
W=doc[0].rect.width; Hh=doc[0].rect.height
BX=33.17; BW=67.0
GREY=(0x9d/255,0x9f/255,0xa2/255); INK=(0.12,0.12,0.12)
font=fitz.Font(fontfile=FONT)
def ctext(page, s, cx, y, size, color):
    vis = s[::-1]
    w = font.text_length(vis, fontsize=size)
    page.insert_text((cx-w/2, y), vis, fontsize=size, fontname='tf', fontfile=FONT, color=color)
for i, page in enumerate(doc):
    n = i+1
    bnd, fol, kind = info.get(n, (False, True, 'text'))
    odd = n % 2 == 1
    if kind in ('oldtitle', 'oldtitle2'):
        page.show_pdf_page(page.rect, t1 if kind == 'oldtitle' else t2, 0, overlay=False)
        continue
    if kind.startswith('old-'):
        page.show_pdf_page(page.rect, fitz.open(ORN+'old/'+kind[4:]+'.pdf'), 0, overlay=False)
        if fol:
            cx = BX + BW/2 if odd else W - BX - BW/2
            ctext(page, heb(n), cx, 545, 11.5, (1,1,1))
        continue
    if kind == 'blank':
        continue
    if kind == 'cover':
        page.show_pdf_page(page.rect, cover, 0, overlay=False)
        continue
    if bnd or kind == 'title':
        r = fitz.Rect(BX, 0, BX+BW, Hh) if odd else fitz.Rect(W-BX-BW, 0, W-BX, Hh)
        page.show_pdf_page(r, band if odd else bandm, 0, overlay=False)
    if fol and kind == 'text':
        if bnd:
            cx = BX + BW/2 if odd else W - BX - BW/2
            for k, w in enumerate(['אעלה', 'את', 'ירושלים']):
                ctext(page, w, cx, 494 + k*11.2, 10.5, GREY)
            ctext(page, heb(n), cx, 545, 11.5, (1,1,1))
        else:
            ctext(page, heb(n), W/2, Hh - 30, 11, INK)
doc.save(dst, garbage=3, deflate=True)
print('saved', dst, len(doc))
