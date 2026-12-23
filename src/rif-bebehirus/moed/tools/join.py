import fitz,sys
F7=fitz.Font(fontfile='/home/claude/er/fonts/frl700.ttf'); D4=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
def build(ed,out):
    E=fitz.open(f"out2/רי״ף עירובין – להדפסה/{ed}/רי״ף עירובין – שלם.pdf")
    P=fitz.open(f"z/פסחים/{ed}/רי״ף פסחים – שלם.pdf")
    Pdiv=fitz.open("z/פסחים/מהדורה רגילה/רי״ף פסחים – שלם.pdf")
    nE,nP=len(E),len(P)
    o=fitz.open()
    o.insert_pdf(E,from_page=0,to_page=nE-3)          # cover, leilui, body (drop blank + back)
    ebody=nE-4
    o.insert_pdf(Pdiv,from_page=0,to_page=0)          # Pesachim title page
    W,H=E[0].rect.width,E[0].rect.height
    o.new_page(-1,width=W,height=H)                    # blank
    start=len(o)
    o.insert_pdf(P,from_page=2,to_page=nP-3)          # Pesachim body
    pbody=nP-4
    for i in range(pbody):
        pg=o[start+i]
        pg.draw_rect(fitz.Rect(253,803,343,825),color=None,fill=(1,1,1))
        s=str(ebody+2+i+1); w=D4.text_length(s,fontsize=10)
        tw=fitz.TextWriter(pg.rect); tw.append((W/2-w/2,817.3),s,font=D4,fontsize=10); tw.write_text(pg,color=(0,0,0))
    if len(o)%2==0: o.new_page(-1,width=W,height=H)
    o.insert_pdf(E,from_page=nE-1,to_page=nE-1)       # back cover
    # cover title
    c=o[0]
    c.add_redact_annot(fitz.Rect(150,428,445,476),fill=None); c.apply_redactions(images=0,graphics=0)
    t='מסכתות עירובין ופסחים'; size=30
    w=F7.text_length(t,fontsize=size)
    tw=fitz.TextWriter(c.rect); tw.append((W/2-w/2,463),t[::-1],font=F7,fontsize=size); tw.write_text(c,color=(0x1a/255,0x2a/255,0x4a/255))
    o.save(out,garbage=4,deflate=True)
    return len(o),ebody,pbody,w
import os
os.makedirs('out3',exist_ok=True)
for ed in ('מהדורה רגילה','מהדורת כבוד'):
    print(ed,build(ed,f'out3/רי״ף עירובין ופסחים – {ed}.pdf'))
