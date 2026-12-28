# כריכה מהודרת לאוצרות חיים (עמוד אחד, A4, לצבע). build: python3 cover_fancy.py -> cover-fancy.pdf
import os,math,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from weasyprint import HTML
N='#16264a'; G='#b08a2e'; G2='#d9b95a'
W,H=210,297; cx=W/2
o=[]
A=o.append
# --- מסגרת: פס מעוטר ---
A(f'<rect x="7" y="7" width="{W-14}" height="{H-14}" fill="none" stroke="{N}" stroke-width="1.8"/>')
A(f'<rect x="9.6" y="9.6" width="{W-19.2}" height="{H-19.2}" fill="none" stroke="{G}" stroke-width="0.5"/>')
A(f'<rect x="18.4" y="18.4" width="{W-36.8}" height="{H-36.8}" fill="none" stroke="{G}" stroke-width="0.5"/>')
A(f'<rect x="20.6" y="20.6" width="{W-41.2}" height="{H-41.2}" fill="none" stroke="{N}" stroke-width="1"/>')
def lozenge(x,y,a=3.1,b=3.1):
    return (f'<path d="M{x:.2f} {y-b:.2f} L{x+a:.2f} {y:.2f} L{x:.2f} {y+b:.2f} L{x-a:.2f} {y:.2f} Z" fill="none" stroke="{N}" stroke-width="0.55"/>'
            f'<path d="M{x:.2f} {y-b*.45:.2f} L{x+a*.45:.2f} {y:.2f} L{x:.2f} {y+b*.45:.2f} L{x-a*.45:.2f} {y:.2f} Z" fill="{G}"/>')
def band(x1,y1,x2,y2,n):
    s=''
    for i in range(n):
        t=(i+.5)/n; x=x1+(x2-x1)*t; y=y1+(y2-y1)*t; s+=lozenge(x,y)
        if i<n-1:
            t2=(i+1)/n; s+=f'<circle cx="{x1+(x2-x1)*t2:.2f}" cy="{y1+(y2-y1)*t2:.2f}" r="0.55" fill="{G}"/>'
    return s
m=14
A(band(24,m,W-24,m,24)); A(band(24,H-m,W-24,H-m,24)); A(band(m,24,m,H-24,36)); A(band(W-m,24,W-m,H-24,36))
def rosette(x,y,r=4.2,n=8,sw=0.45):
    s=f'<g transform="translate({x},{y})">'
    for i in range(n):
        s+=f'<path d="M0 0 C{r*.35:.2f} {-r*.45:.2f} {r*.35:.2f} {-r*.9:.2f} 0 {-r:.2f} C{-r*.35:.2f} {-r*.9:.2f} {-r*.35:.2f} {-r*.45:.2f} 0 0Z" transform="rotate({i*360/n})" fill="{G if i%2 else "none"}" stroke="{N}" stroke-width="{sw}"/>'
    return s+f'<circle r="{r*.2:.2f}" fill="{N}"/></g>'
for x in(m,W-m):
    for y in(m,H-m):
        A(f'<rect x="{x-4.4}" y="{y-4.4}" width="8.8" height="8.8" fill="#fff" stroke="{N}" stroke-width="0.6"/>'+rosette(x,y,3.9))
# --- זוהר סביב השם ---
sy=55
for i,d in enumerate(range(0,360,5)):
    a=math.radians(d); r1=27; r2=27+(13 if i%4==0 else 6 if i%2==0 else 9)
    # הקרניים למטה קצרות, כדי שלא יכנסו לפסוק
    if 25<d<155: r2=min(r2,27+5)
    A(f'<line x1="{cx+math.cos(a)*r1:.2f}" y1="{sy+math.sin(a)*r1*.62:.2f}" x2="{cx+math.cos(a)*r2:.2f}" y2="{sy+math.sin(a)*r2*.62:.2f}" stroke="{G if i%2 else G2}" stroke-width="{0.5 if i%4==0 else 0.3}"/>')
A(f'<ellipse cx="{cx}" cy="{sy}" rx="25" ry="16" fill="none" stroke="{G}" stroke-width="0.35"/>')
# --- שער: עמודים וקשת ---
x1,x2,top,base=36,174,104,262; r=(x2-x1)/2; sp=top+r
A(f'<path d="M{x1} {sp} A{r} {r} 0 0 1 {x2} {sp}" fill="none" stroke="{N}" stroke-width="1.3"/>')
A(f'<path d="M{x1+3.5} {sp} A{r-3.5} {r-3.5} 0 0 1 {x2-3.5} {sp}" fill="none" stroke="{G}" stroke-width="0.5"/>')
A(f'<path d="M{x1-3.5} {sp} A{r+3.5} {r+3.5} 0 0 1 {x2+3.5} {sp}" fill="none" stroke="{G}" stroke-width="0.5"/>')
A(f'<path d="M{x1-7} {sp} A{r+7} {r+7} 0 0 1 {x2+7} {sp}" fill="none" stroke="{N}" stroke-width="0.7"/>')
# חרוזים על הקשת
for d in range(4,177,4):
    a=math.radians(d); A(f'<circle cx="{cx-math.cos(a)*(r+1.75):.2f}" cy="{sp-math.sin(a)*(r+1.75):.2f}" r="0.6" fill="{G}"/>')
# אבן הראשה
A(f'<path d="M{cx-5} {top-8} L{cx+5} {top-8} L{cx+3.4} {top+5} L{cx-3.4} {top+5} Z" fill="#fff" stroke="{N}" stroke-width="0.8"/>'+lozenge(cx,top-1.5,2.2,3.6))
def column(x):
    s=''
    # גוף העמוד עם חריצים
    s+=f'<rect x="{x-5}" y="{sp+7}" width="10" height="{base-sp-14}" fill="#fff" stroke="{N}" stroke-width="0.9"/>'
    for dx in(-2.5,0,2.5): s+=f'<line x1="{x+dx}" y1="{sp+9}" x2="{x+dx}" y2="{base-9}" stroke="{G}" stroke-width="0.4"/>'
    # כותרת העמוד
    s+=f'<path d="M{x-5} {sp+7} L{x-8.5} {sp+2.5} L{x+8.5} {sp+2.5} L{x+5} {sp+7} Z" fill="#fff" stroke="{N}" stroke-width="0.8"/>'
    s+=f'<rect x="{x-9.5}" y="{sp-0.2}" width="19" height="2.7" fill="{N}"/>'
    s+=f'<path d="M{x-8.5} {sp+4.6} c-3.2 -.2 -3.2 -4 0 -3.6 M{x+8.5} {sp+4.6} c3.2 -.2 3.2 -4 0 -3.6" fill="none" stroke="{G}" stroke-width="0.6"/>'
    # בסיס
    s+=f'<path d="M{x-5} {base-7} L{x-8} {base-3.5} L{x+8} {base-3.5} L{x+5} {base-7} Z" fill="#fff" stroke="{N}" stroke-width="0.8"/>'
    s+=f'<rect x="{x-9.5}" y="{base-3.5}" width="19" height="2.4" fill="{N}"/><rect x="{x-11.5}" y="{base-1.1}" width="23" height="2.6" fill="#fff" stroke="{N}" stroke-width="0.8"/>'
    return s
A(column(x1)); A(column(x2))
# מדרגה תחתונה
A(f'<line x1="26" y1="{base+3.6}" x2="{W-26}" y2="{base+3.6}" stroke="{N}" stroke-width="0.9"/><line x1="26" y1="{base+5.4}" x2="{W-26}" y2="{base+5.4}" stroke="{G}" stroke-width="0.45"/>')
# --- עיטורי ענפים בפינות שמעל הקשת ---
def spray(x,y,flip):
    s=f'<g transform="translate({x},{y}) scale({flip},1)" fill="none" stroke="{G}" stroke-width="0.5" stroke-linecap="round">'
    s+='<path d="M0 0 C8 -3 15 2 16 10 C17 17 11 21 7 18 C3 15 6 10 10 12"/>'
    s+='<path d="M0 0 C-2 9 3 17 0 26 C-2 32 -9 32 -9 27 C-9 23 -4 23 -4 26"/>'
    s+='<path d="M1 0 C6 5 6 13 3 20"/>'
    for (lx,ly,rot) in((6,-1.2,20),(12,2,60),(15.5,8,110),(-1,8,170),(1.2,15,200),(1.5,21,160),(4.5,6,120),(4.8,13,150)):
        s+=f'<path d="M0 0 C1.6 -1.6 4 -1.6 5.4 0 C4 1.6 1.6 1.6 0 0Z" transform="translate({lx},{ly}) rotate({rot})" fill="{G}" stroke="none"/>'
    return s+'</g>'+rosette(x,y,3.3,6,0.4)
A(spray(28,112,1)); A(spray(W-28,112,-1))
def rule(y,w):
    h=w/2
    return (f'<line x1="{cx-h}" y1="{y}" x2="{cx-8}" y2="{y}" stroke="{G}" stroke-width="0.45"/><line x1="{cx+8}" y1="{y}" x2="{cx+h}" y2="{y}" stroke="{G}" stroke-width="0.45"/>'
            f'<path d="M{cx-h} {y} c-3 -2.4 -6 0 -4 2 M{cx+h} {y} c3 -2.4 6 0 4 2" fill="none" stroke="{G}" stroke-width="0.45"/>'+lozenge(cx,y,4.4,3))
A(rule(178,74)); A(rule(222,56))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm" style="position:absolute;top:0;left:0">{"".join(o)}</svg>'
shem=re.search(r'<div class="shem">(.*?)</div>\n',open('front.html',encoding='utf8').read(),re.S).group(1)
shem=shem.replace('class="nk"','class="nk" fill="'+N+'"')
TITLE='אוצרות חיים'
html=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:K;src:url(fonts/KeterYG-Medium.ttf)}}@font-face{{font-family:K;font-weight:bold;src:url(fonts/KeterYG-Heavy.ttf)}}@font-face{{font-family:ST;src:url(fonts/Stam.ttf)}}
@page{{size:A4;margin:0}} body{{margin:0;font-family:K;color:{N}}} .pg{{position:relative;width:210mm;height:297mm}}
.t{{position:absolute;left:0;right:0;text-align:center}}
.bsd{{top:23.5mm;right:26mm;left:auto;font-size:11pt}}
.shem{{top:41mm;direction:rtl}} .ot{{display:inline-block;text-align:center;margin:0 -0.7mm}} .ot .l{{display:block;font-family:ST;font-size:60pt;line-height:1.05}} .nk{{display:block;width:8.2mm;height:5.9mm;margin:0 auto;fill:{N}}}
.pasuk{{top:76mm;font-size:27pt;font-family:ST;line-height:1.3;word-spacing:1.5pt}} .pm{{top:90.5mm;font-size:9.5pt;color:{G}}}
.sefer{{top:124mm;font-size:17pt;color:{G};letter-spacing:1pt}}
.title{{top:133mm;font-size:62pt;font-weight:bold;line-height:1.15}} .sh{{color:{G2};margin:.7mm -.7mm 0 0}}
.auth{{top:185mm;font-size:22pt;line-height:1.45}} .auth small{{font-size:15pt}}
.sub{{top:229mm;font-size:15pt}}
.pas{{top:243mm;font-size:13pt;line-height:1.5}} .pas small{{font-size:9.5pt;color:{G}}}
</style></head><body><div class="pg">{svg}
<div class="t bsd">בס"ד</div>
<div class="t shem">{shem}</div>
<div class="t pasuk">בשמים הכין כסאו ומלכותו בכל משלה</div><div class="t pm">(תהלים קג, יט)</div>
<div class="t sefer">ספר</div>
<div class="t title sh">{TITLE}</div><div class="t title">{TITLE}</div>
<div class="t auth">לרבינו חיים ויטאל<br><small>מפי רבו רבינו יצחק לוריא<br>זכרונם לחיי העולם הבא</small></div>
<div class="t sub">@@SUB@@</div>
<div class="t pas">@@PAS@@</div>
</div></body></html>'''
PAS='כִּי עִמְּךָ מְקוֹר חַיִּים, בְּאוֹרְךָ נִרְאֶה אוֹר<br><small>(תהלים לו, י)</small>'
HTML(string=html.replace('@@SUB@@','').replace('@@PAS@@',PAS),base_url='.').write_pdf('cover-fancy.pdf')
print('ok')
