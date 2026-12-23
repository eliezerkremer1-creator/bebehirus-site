import sys, json, asyncio
from playwright.async_api import async_playwright
F='/home/claude/tur/fonts/'
FR=F+'fontsource-frank-ruhl-libre-5.3.0/files/frank-ruhl-libre-hebrew-%s-normal.woff2'
DL=F+'fontsource-david-libre-5.3.0/files/david-libre-hebrew-%s-normal.woff2'

GOLD='#3a64a8'; NAVY='#1b2c52'

def corner(rot):
    return f'''<svg class="cn" style="transform:{rot}" viewBox="0 0 100 100"><g fill="none" stroke="{GOLD}" stroke-width="1.6">
<path d="M4 60 V4 H60"/><path d="M12 48 V12 H48"/>
<path d="M12 12 C30 14 38 22 40 40 C22 38 14 30 12 12 Z" fill="{GOLD}" fill-opacity=".9"/>
<circle cx="48" cy="12" r="3" fill="{GOLD}"/><circle cx="12" cy="48" r="3" fill="{GOLD}"/>
<path d="M60 4 q8 0 12 6" /><path d="M4 60 q0 8 6 12"/></g></svg>'''

ORN=f'''<svg class="orn" viewBox="0 0 300 30"><g fill="none" stroke="{GOLD}" stroke-width="1.4">
<path d="M10 15 H120"/><path d="M180 15 H290"/>
<path d="M150 3 L162 15 L150 27 L138 15 Z" fill="{GOLD}"/>
<circle cx="128" cy="15" r="3" fill="{GOLD}"/><circle cx="172" cy="15" r="3" fill="{GOLD}"/>
<path d="M120 15 q-10 -10 -22 -4"/><path d="M180 15 q10 -10 22 -4"/>
<path d="M120 15 q-10 10 -22 4"/><path d="M180 15 q10 10 22 4"/></g></svg>'''

CSS=f'''
@font-face{{font-family:FR;src:url(file://{FR%'400'});font-weight:400}}
@font-face{{font-family:FR;src:url(file://{FR%'700'});font-weight:700}}
@font-face{{font-family:FR;src:url(file://{FR%'900'});font-weight:900}}
@font-face{{font-family:DL;src:url(file://{DL%'400'});font-weight:400}}
@font-face{{font-family:DL;src:url(file://{DL%'700'});font-weight:700}}
@page{{size:A4;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{direction:rtl;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;background:radial-gradient(ellipse at 50% 38%,#ffffff 0%,#f3f6fc 70%,#e6ecf8 100%);position:relative;overflow:hidden;page-break-after:always;color:{GOLD};font-family:FR}}
.f1{{position:absolute;inset:9mm;border:1.1mm solid {NAVY}}}
.f2{{position:absolute;inset:13mm;border:.5mm solid {GOLD}}}
.f3{{position:absolute;inset:15mm;border:.25mm solid {NAVY}}}
.cn{{position:absolute;width:34mm;height:34mm}}
.c1{{top:15.5mm;right:15.5mm}} .c2{{top:15.5mm;left:15.5mm}} .c3{{bottom:15.5mm;left:15.5mm}} .c4{{bottom:15.5mm;right:15.5mm}}
.in{{position:absolute;inset:24mm 22mm;display:flex;flex-direction:column;align-items:center;text-align:center}}
.bs{{font-family:DL;font-size:13pt;letter-spacing:1pt;color:{NAVY}}}
.t1{{font-weight:900;font-size:66pt;line-height:1.05;margin-top:30mm;color:{NAVY}}}
.t2{{font-weight:900;font-size:66pt;line-height:1.05;color:{NAVY}}}
.t3{{font-weight:700;font-size:34pt;margin-top:4mm;letter-spacing:3pt;color:#9a1d4f}}
.halo{{position:absolute;top:22mm;left:50%;width:140mm;height:140mm;margin-left:-70mm;border-radius:50%;border:.5mm solid rgba(58,100,168,.45);box-shadow:0 0 0 3mm rgba(58,100,168,.08),inset 0 0 0 4mm rgba(58,100,168,.06)}}.t1,.t2,.t3{{position:relative}}.orn{{width:120mm;height:12mm;margin:9mm 0}}
.hl{{font-weight:900;font-size:34pt;color:#fff;margin-top:2mm;background:linear-gradient(180deg,#24396a,{NAVY});padding:2mm 22mm 3mm;position:relative;clip-path:polygon(0 0,100% 0,96% 50%,100% 100%,0 100%,4% 50%);box-shadow:inset 0 0 0 .8mm #9a1d4f}}
.ch{{font-family:DL;font-weight:700;font-size:18pt;margin-top:5mm;color:#9a1d4f}}
.desc{{font-family:DL;font-size:12.5pt;line-height:1.7;margin-top:auto;color:#333;max-width:150mm}}
.panel{{border:.4mm solid {GOLD};background:rgba(255,255,255,.7);padding:5mm 9mm;border-radius:2mm}}
.slog{{font-weight:700;font-size:22pt;line-height:1.75;color:{NAVY};margin-top:55mm}}.src{{font-family:DL;font-size:13pt;color:#333;margin-top:4mm}}
.mail{{font-family:DL;font-size:13pt;margin-top:auto;color:#333;line-height:1.8}}
.wh{{background:#fff!important;color:#222}}.wh .slog{{color:#222}}.wh .src,.wh .mail{{color:#444}}.ser{{font-weight:900;font-size:22pt;color:{NAVY}}}
'''

def front(hil,ch):
    return f'''<div class="pg"><div class="f1"></div><div class="f2"></div><div class="f3"></div>
{corner('scaleX(-1)').replace('class="cn"','class="cn c1"')}{corner('none').replace('class="cn"','class="cn c2"')}{corner('scaleY(-1)').replace('class="cn"','class="cn c3"')}{corner('scale(-1,-1)').replace('class="cn"','class="cn c4"')}
<div class="in"><div class="bs">בסייעתא דשמיא</div>
<div class="halo"></div><div class="t1">טור</div><div class="t2">שולחן ערוך</div><div class="t3">בבהירות</div>
{ORN}<div class="hl">{hil}</div><div class="ch">{ch}</div>
<div class="desc panel">הטור, ותחתיו השולחן ערוך והרמ״א – מסודרים לפי העניין,<br>עם מראי מקומות וביאורים קצרים על פי הבית יוסף ושאר המפרשים</div></div></div>'''

def back():
    return f'''<div class="pg wh"><div class="in"><div class="slog">״וְשִׁנַּנְתָּם לְבָנֶיךָ – שֶׁיְּהוּ מְחֻדָּדִים בְּתוֹךְ פִּיךָ,<br>שֶׁכְּשֶׁאָדָם שׁוֹאֶלְךָ דָּבָר<br>לֹא תְּהֵא מְגַמְגֵּם בּוֹ,<br>אֶלָּא תְּהֵא אוֹמְרוֹ לוֹ מִיָּד״</div><div class="src">(ספרי, דברים פיסקא לד)</div>
<div class="mail">להערות ולתיקונים, ולקבלת הספר:<br><span style="direction:ltr;unicode-bidi:embed">bebehirus@gmail.com</span></div></div></div>'''

async def main(out, vols):
    html='<html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+''.join(front(h,c)+back() for h,c in vols)+'</body></html>'
    open(out.replace('.pdf','.html'),'w').write(html)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file://'+out.replace('.pdf','.html')); await pg.wait_for_timeout(800)
        await pg.pdf(path=out, format='A4', print_background=True)
        await b.close()

if __name__=='__main__':
    out=sys.argv[1]; vols=json.loads(sys.argv[2])
    asyncio.run(main(out, vols))
