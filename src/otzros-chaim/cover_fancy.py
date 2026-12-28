# כריכה מהודרת לאוצרות חיים (עמוד אחד, A4, לצבע). build: python3 cover_fancy.py -> cover-fancy.pdf
import os,math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from weasyprint import HTML
N='#1b2a4a'; G='#a8842c'
W,H=210,297
def corner(x,y,sx,sy):
    return f'''<g transform="translate({x},{y}) scale({sx},{sy})" fill="none" stroke="{G}" stroke-width="0.45" stroke-linecap="round">
<path d="M0 0 H34 M0 0 V34"/><path d="M3 3 H26 M3 3 V26" stroke="{N}" stroke-width="0.9"/>
<path d="M6 6 C16 6 20 10 20 16 C20 20 16 22 14 19 C12 16 16 14 17 16"/>
<path d="M6 6 C6 16 10 20 16 20 C20 20 22 16 19 14 C16 12 14 16 16 17"/>
<path d="M6 6 L12 12"/><circle cx="6" cy="6" r="1.1" fill="{G}" stroke="none"/>
<path d="M28 3 q3 3 0 6 q-3 -3 0 -6z M3 28 q3 3 6 0 q-3 -3 -6 0z" fill="{G}" stroke="none"/></g>'''
def rule(cx,cy,w):
    h=w/2
    return f'''<g stroke="{G}" stroke-width="0.4" fill="none"><line x1="{cx-h}" y1="{cy}" x2="{cx-7}" y2="{cy}"/><line x1="{cx+7}" y1="{cy}" x2="{cx+h}" y2="{cy}"/>
<path d="M{cx} {cy-3.2} L{cx+4.2} {cy} L{cx} {cy+3.2} L{cx-4.2} {cy} Z"/><path d="M{cx} {cy-1.5} L{cx+2} {cy} L{cx} {cy+1.5} L{cx-2} {cy} Z" fill="{N}" stroke="none"/>
<circle cx="{cx-h}" cy="{cy}" r="0.8" fill="{G}"/><circle cx="{cx+h}" cy="{cy}" r="0.8" fill="{G}"/></g>'''
# קשת: שני עמודים וקשת מעל הכותרת
ax1,ax2,ay,at=30,180,236,70; r=(ax2-ax1)/2; cx=W/2
arch=f'''<g fill="none" stroke="{N}" stroke-width="0.9"><path d="M{ax1} {ay} V{at+r} A{r} {r} 0 0 1 {ax2} {at+r} V{ay}"/></g>
<g fill="none" stroke="{G}" stroke-width="0.45"><path d="M{ax1+3} {ay} V{at+r} A{r-3} {r-3} 0 0 1 {ax2-3} {at+r} V{ay}"/><path d="M{ax1-3} {ay} V{at+r} A{r+3} {r+3} 0 0 1 {ax2+3} {at+r} V{ay}"/>
<path d="M{ax1-7} {ay} H{ax1+7} M{ax2-7} {ay} H{ax2+7} M{ax1-9} {ay+3} H{ax1+9} M{ax2-9} {ay+3} H{ax2+9}" stroke="{N}" stroke-width="0.9"/></g>'''
# עיטור בראש הקשת: כתר קטן של קרניים
rays=''.join(f'<line x1="{cx+math.cos(a)*(r+6):.2f}" y1="{at+r-math.sin(a)*(r+6):.2f}" x2="{cx+math.cos(a)*(r+6+(5 if i%2 else 8)):.2f}" y2="{at+r-math.sin(a)*(r+6+(5 if i%2 else 8)):.2f}"/>' for i,a in enumerate([math.radians(d) for d in range(20,161,5)]))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm" style="position:absolute;top:0;left:0">
<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="{N}" stroke-width="1.6"/>
<rect x="12" y="12" width="{W-24}" height="{H-24}" fill="none" stroke="{G}" stroke-width="0.5"/>
<rect x="14" y="14" width="{W-28}" height="{H-28}" fill="none" stroke="{N}" stroke-width="0.35"/>
{corner(16,16,1,1)}{corner(W-16,16,-1,1)}{corner(16,H-16,1,-1)}{corner(W-16,H-16,-1,-1)}
{arch}<g stroke="{G}" stroke-width="0.35">{rays}</g>
{rule(cx,150,70)}{rule(cx,206,50)}{rule(cx,258,90)}</svg>'''
html=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:K;src:url(fonts/KeterYG-Medium.ttf)}}@font-face{{font-family:K;font-weight:bold;src:url(fonts/KeterYG-Heavy.ttf)}}
@page{{size:A4;margin:0}} body{{margin:0;font-family:K;color:{N}}} .pg{{position:relative;width:210mm;height:297mm}}
.t{{position:absolute;left:0;right:0;text-align:center}}
.bsd{{top:27mm;font-size:13pt}}
.sefer{{top:90mm;font-size:17pt;letter-spacing:.5pt;color:{G}}}
.title{{top:100mm;font-size:58pt;font-weight:bold;line-height:1.15}}
.auth{{top:158mm;font-size:21pt;line-height:1.5}} .auth small{{font-size:15pt}}
.sub{{top:212mm;font-size:14pt;color:{G}}}
.pas{{top:263mm;font-size:13pt;line-height:1.5}} .pas small{{font-size:9.5pt;color:{G}}}
</style></head><body><div class="pg">{svg}
<div class="t bsd">בס"ד</div>
<div class="t sefer">ספר</div>
<div class="t title">אוצרות חיים</div>
<div class="t auth">לרבינו חיים ויטאל<br><small>מפי רבו רבינו יצחק לוריא<br>זכרונם לחיי העולם הבא</small></div>
<div class="t sub">@@SUB@@</div>
<div class="t pas">@@PAS@@</div>
</div></body></html>'''
PAS='כִּי עִמְּךָ מְקוֹר חַיִּים, בְּאוֹרְךָ נִרְאֶה אוֹר<br><small>(תהלים לו, י)</small>'
HTML(string=html.replace('@@SUB@@','').replace('@@PAS@@',PAS),base_url='.').write_pdf('cover-fancy.pdf')
print('ok')
