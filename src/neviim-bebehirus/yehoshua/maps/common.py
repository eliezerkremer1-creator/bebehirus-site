import re,sys,asyncio
src=open('/home/claude/sp/vayishlach/print/print2.py',encoding='utf8').read();ns={}
for l in src.split('\n'):
    if re.match(r'^(FD|FA|FS)=',l): exec(l,ns)
FD,FA,FS=ns['FD'],ns['FA'],ns['FS']
FONTS='''
@font-face{font-family:FR;font-weight:400;src:url(file://FRH4),url(file://FRL4)}
@font-face{font-family:FR;font-weight:700;src:url(file://FRH7),url(file://FRL7)}
@font-face{font-family:AS;font-weight:400;src:url(file://ASH4),url(file://ASL4)}
@font-face{font-family:AS;font-weight:700;src:url(file://ASH7),url(file://ASL7)}
@font-face{font-family:SZ;src:url(file://SUEZ)}
'''
for k,v in {'FRH4':FD%('hebrew','400'),'FRL4':FD%('latin','400'),'FRH7':FD%('hebrew','700'),'FRL7':FD%('latin','700'),'ASH4':FA%('hebrew','400'),'ASL4':FA%('latin','400'),'ASH7':FA%('hebrew','700'),'ASL7':FA%('latin','700'),'SUEZ':FS}.items(): FONTS=FONTS.replace(k,v)
MAPCSS='''
.mp{border:1pt solid #c9a86a;outline:.5pt solid #c9a86a;outline-offset:-1.8mm;padding:5mm 6mm 4mm;margin:2mm 0 4mm;break-inside:avoid;direction:rtl}
.mp h3{font-family:SZ,FR,serif;font-weight:400;font-size:16pt;color:#1f2a44;text-align:center;margin:0}
.mp .sub{font-family:AS,sans-serif;font-size:8.5pt;color:#555;text-align:center;margin:.5mm 0 2mm}
.mp svg{display:block;width:100%;height:auto}
.mp svg text{font-family:AS,sans-serif}
.mp .ft{font-family:AS,sans-serif;font-size:8.3pt;color:#555;text-align:center;margin-top:2mm;line-height:1.4}
'''
NAVY='#1f2a44';GOLD='#9a7b2f';WATER='#bcd6e6';WATERD='#5b8fae';LAND='#f7f4ec';RED='#a23b2a';GREEN='#4d7a4a'
def T(x,y,s,size=13,fill='#111',w=400,anchor='middle',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}" direction="rtl" {extra}>{s}</text>'
def box(x,y,w,h,fill='#fff',stroke=NAVY,sw=1,rx=4,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def lab(x,y,s,size=12,fill='#111',w=400,pad=5,bg='#fff',stroke='none'):
    wd=len(s)*size*0.56+2*pad
    return box(x-wd/2,y-size*0.95,wd,size*1.35,fill=bg,stroke=stroke,rx=3)+T(x,y,s,size,fill,w)
DEFS='''<defs>
<marker id="ar" markerWidth="11" markerHeight="11" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L9,4.5 L0,9 z" fill="#1f2a44"/></marker>
<marker id="arr" markerWidth="11" markerHeight="11" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L9,4.5 L0,9 z" fill="#a23b2a"/></marker>
<marker id="arg" markerWidth="11" markerHeight="11" refX="8" refY="4.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L9,4.5 L0,9 z" fill="#4d7a4a"/></marker>
</defs>'''
def arrow(x1,y1,x2,y2,color=NAVY,sw=2,dash=''):
    m={'#1f2a44':'ar','#a23b2a':'arr','#4d7a4a':'arg'}[color]
    d=f'stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" marker-end="url(#{m})" {d}/>'
def path(d,color=NAVY,sw=2,dash='',mark=True,fill='none'):
    m={'#1f2a44':'ar','#a23b2a':'arr','#4d7a4a':'arg'}.get(color,'ar')
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}" '+(f'stroke-dasharray="{dash}" ' if dash else '')+(f'marker-end="url(#{m})"' if mark else '')+'/>'
def compass(x,y):
    return f'<g transform="translate({x},{y})"><line x1="0" y1="18" x2="0" y2="-18" stroke="#1f2a44" stroke-width="1.5" marker-end="url(#ar)"/>'+T(0,-24,'צפון',10,NAVY,700)+'</g>'
def block(title,sub,W,H,svg,ft=''):
    return f'<div class="mp"><h3>{title}</h3><div class="sub">{sub}</div><svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{DEFS}{svg}</svg>'+(f'<div class="ft">{ft}</div>' if ft else '')+'</div>'
def save(name,html):
    open(f'/home/claude/sp/yehoshua/maps/{name}.html','w',encoding='utf8').write(html)
    full=f'<!doctype html><html><head><meta charset="utf8"><style>{FONTS}{MAPCSS}body{{margin:0;width:172mm;padding:3mm;background:#fff}}</style></head><body>{html}</body></html>'
    open(f'/tmp/{name}_full.html','w',encoding='utf8').write(full)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':700,'height':900},device_scale_factor=2)
        pg.goto(f'file:///tmp/{name}_full.html');pg.wait_for_timeout(400)
        pg.screenshot(path=f'/home/claude/sp/yehoshua/maps/{name}.png',full_page=True);b.close()
