import pymupdf as f
old=f.open('src/old.pdf'); nt=f.open('/tmp/oldp1_notext.pdf')
B=6.83; W0,H0=438.85,608.93
FB='/usr/share/fonts/truetype/culmus-fancy/TaameyFrankCLM-Bold.ttf'; FM='/usr/share/fonts/truetype/culmus-fancy/TaameyFrankCLM-Medium.ttf'
font_b=f.Font(fontfile=FB); font_m=f.Font(fontfile=FM)
css=f"@font-face{{font-family:tfb;src:url({FB});}} @font-face{{font-family:tfm;src:url({FM});}} div{{direction:rtl;text-align:right;color:#231f20;}}"
def put(page, txt, fam, fnt, size, ytop):
    w=fnt.text_length(txt, fontsize=size)*1.06+4
    x0=92.9-B
    page.insert_htmlbox(f.Rect(x0, ytop-B, x0+w, ytop-B+size*1.8), f'<div style="font-family:{fam};font-size:{size}px">{txt}</div>', css=css)
def build(kind, y0, y1, lines):
    out=f.open(); p=out.new_page(width=425.2,height=595.28)
    def seg(src, a, b):
        p.show_pdf_page(f.Rect(0,a-B,425.2,b-B), src, 0, clip=f.Rect(B,a,W0-B,b))
    seg(old, B, y0); seg(nt, y0, y1); seg(old, y1, H0-B)
    for l in lines: put(p,*l)
    out.save(f'orn/{kind}.pdf'); out[0].get_pixmap(dpi=70).save(f'/tmp/{kind}.png')
build('t1', 431.5, 463.6, [('יהושע מנחם ועטיל שטרנבוך','tfb',font_b,16.5,429.0),('אור לכ"ב טבת תשפ"ז','tfm',font_m,11.4,449.4)])
build('t2', 401.5, 478.5, [("חלק ב'",'tfb',font_b,22,402),('בענין ארץ ישראל ויישובה','tfm',font_m,12,432)])
