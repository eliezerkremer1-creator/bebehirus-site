# שם הוי"ה בכתב סת"ם עם ניקוד – דף A4 לרוחב
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as FT
from fontTools.pens.boundsPen import BoundsPen
FONT='/usr/share/fonts/truetype/culmus/StamAshkenazCLM.ttf'
pdfmetrics.registerFont(TTFont('Stam',FONT))
ft=FT(FONT); cmap=ft.getBestCmap(); gs=ft.getGlyphSet(); upm=ft['head'].unitsPerEm
def bbox(ch):
    p=BoundsPen(gs); gs[cmap[ord(ch)]].draw(p); return p.bounds
def adv(ch): return ft['hmtx'][cmap[ord(ch)]][0]
W,H=landscape(A4); size=400; s=size/upm
word='הוהי'  # סדר חזותי משמאל לימין: ה ו ה י
total=sum(adv(c) for c in word)*s
x=(W-total)/2; base=H/2-110
c=canvas.Canvas('shem.pdf',pagesize=(W,H)); c.setTitle('שם הוי"ה')
# רקע תכלת
from reportlab.lib.colors import HexColor
m=22; bw=34
c.setFillColor(HexColor('#3fa9e0')); c.rect(m,m,W-2*m,H-2*m,stroke=0,fill=1)
c.setFillColor(HexColor('#ffffff')); c.rect(m+bw,m+bw,W-2*(m+bw),H-2*(m+bw),stroke=0,fill=1)
c.setFillColor(HexColor('#000000'))
c.setFont('Stam',size); pos=[]
for ch in word:
    c.drawString(x,base,ch); b=bbox(ch); pos.append((ch,x+b[0]*s,x+b[2]*s,base+b[1]*s,base+b[3]*s)); x+=adv(ch)*s
r=size*0.045; gap=size*0.06
def dot(cx,cy): c.circle(cx,cy,r,stroke=0,fill=1)
he1=pos[2]; vav=pos[1]; yod=pos[3]
top=min(p[3] for p in pos)-gap
# ניקוד יִרְאָה (משנה ברורה סי' א ס"ק ד): חיריק תחת היו"ד
cx=(yod[1]+yod[2])/2; dot(cx,top-r)
# שוא תחת ה"א הראשונה
cx=(he1[1]+he1[2])/2; dot(cx,top-r); dot(cx,top-r*4)
# קמץ תחת הוא"ו
cx=(vav[1]+vav[2])/2; y=top-r
bw=size*0.16; c.rect(cx-bw/2,y-r*0.5,bw,r*1.1,stroke=0,fill=1)
c.rect(cx-r*0.55,y-r*3.2,r*1.1,r*2.8,stroke=0,fill=1)
c.showPage(); c.save()
