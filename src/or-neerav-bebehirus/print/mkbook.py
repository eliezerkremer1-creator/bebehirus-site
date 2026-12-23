import re,asyncio,json
from playwright.async_api import async_playwright
from pypdf import PdfReader,PdfWriter,Transformation,PageObject
p=open('pr/print.html',encoding='utf8').read()
a='<h2 id="mf">'; assert p.count(a)==1; p=p.replace(a,'<h2 id="mf" class="sp">')
p=p.replace('</head>','<style>.mfr{display:flex;justify-content:space-between;gap:8px}.mfp{white-space:nowrap}</style></head>')
open('pr/print2.html','w',encoding='utf8').write(p)
head=re.search(r'<style>@font-face.*?</style>',p,re.S).group(0)
def cover(vol,parts,back=False):
    if back:
        body='<div class="fr"><div class="in"><div class="ps">וּמָתוֹק הָאוֹר<br>וְטוֹב לַעֵינַיִם<br>לִרְאוֹת אֶת־הַשָּׁמֶשׁ</div><div class="rf">קהלת יא, ז</div></div></div>'
    else:
        body=f'<div class="fr"><div class="in"><div class="sm">ספר</div><div class="ti">אור נערב</div><div class="bb">בבהירות</div><div class="au">לרבי משה קורדובירו זצ"ל</div><div class="ds">מסודר לפי העניין<br>עם מהלך הפרק וסיכומו, תרגום לשון הזוהר,<br>ביאור קצר במקום הצורך, ותורה אור השלם</div><div class="vo">{vol}<br>{parts}</div></div></div>'
    return '<!doctype html><html dir="rtl" lang="he"><head><meta charset="utf-8">'+head+'''<style>@page{size:640px 905px;margin:0}html,body{margin:0;background:#fff}
.fr{width:640px;height:905px;box-sizing:border-box;padding:38px}.in{height:100%;box-sizing:border-box;border:3px double #1f2f55;outline:1px solid #b08d3c;outline-offset:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-family:"Frank Ruhl Libre",serif;color:#1f2f55;padding:30px}
.sm{font-size:26px}.ti{font-size:84px;font-weight:700;line-height:1.1}.bb{font-size:50px;font-weight:500;color:#8a6a1e;margin-top:6px}.au{font-size:26px;margin-top:38px}
.ds{font-family:Heebo,sans-serif;font-size:17px;line-height:1.7;margin-top:46px;color:#222}.vo{font-size:26px;font-weight:700;margin-top:60px;line-height:1.5}
.ps{font-size:46px;font-weight:500;line-height:1.6}.rf{font-family:Heebo,sans-serif;font-size:17px;margin-top:22px;color:#444}</style></head><body>'''+body+'</body></html>'
VOLS=[('חוברת א','חלקים א–ב','<h2 id="p1"','<h2 id="p3"'),('חוברת ב','חלקים ג–ה','<h2 id="p3"','<h2 id="p6"'),('חוברת ג','חלקים ו–ז','<h2 id="p6"','<h2 id="mf"')]
m0=p.index('<main>')+6; m1=p.index('</main>')
inner=p[m0:m1]; mfi=inner.index('<h2 id="mf"'); MF=inner[mfi:]
def doc(body): return p[:m0]+body+p[m1:]
async def render(pg,html,path):
    open('pr/tmp.html','w',encoding='utf8').write(html)
    await pg.goto('file:///home/claude/work/pr/tmp.html'); await pg.wait_for_timeout(4500)
    nums=await pg.evaluate("""()=>{const o={};document.querySelectorAll('[id]').forEach(e=>{const s=e.closest('section.sheet');if(s){const pn=s.querySelector('.pn');o[e.id]=pn?pn.textContent.trim():''}});return o}""")
    return nums
async def main():
    res=[]
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':656,'height':905}); await pg.emulate_media(media='print',color_scheme='light')
        for i,(v,pt,a,bn) in enumerate(VOLS):
            ia=0 if i==0 else inner.index(a); ib=inner.index(bn)
            nums=await render(pg,doc(inner[ia:ib]),None)
            await pg.pdf(path=f'pr/body{i}.pdf',prefer_css_page_size=True)
            await render(pg,doc(MF),None)
            await pg.evaluate("""(nums)=>{document.querySelectorAll('.mfp').forEach(m=>{m.textContent=nums[m.dataset.t]||''});document.querySelectorAll('.pn').forEach(e=>e.textContent='')}""",nums)
            await pg.pdf(path=f'pr/mf{i}.pdf',prefer_css_page_size=True)
            if i==1: await pg.locator('section.sheet').first.screenshot(path='pr/mf.png')
            for nm,bk in (('c',False),('k',True)):
                await pg.set_content(cover(v,pt,bk)); await pg.wait_for_timeout(800); await pg.pdf(path=f'pr/{nm}{i}.pdf',prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
W,H=841.89,595.28; hw=W/2
def impose(pages,out):
    N=len(pages); assert N%4==0
    w=PdfWriter()
    def put(sheet,pg,left):
        if pg is None: return
        sw,sh=float(pg.mediabox.width),float(pg.mediabox.height); s=min(hw/sw,H/sh)
        tx=(0 if left else hw)+(hw-sw*s)/2; ty=(H-sh*s)/2
        sheet.merge_transformed_page(pg,Transformation().scale(s).translate(tx,ty))
    for k in range(1,N//4+1):
        o=PageObject.create_blank_page(width=W,height=H); put(o,pages[2*k-2],True); put(o,pages[N-2*k+1],False); w.add_page(o)
        i=PageObject.create_blank_page(width=W,height=H); put(i,pages[N-2*k],True); put(i,pages[2*k-1],False); w.add_page(i)
    w.write(out); return N//4
for i,(v,pt,a,bn) in enumerate(VOLS):
    content=list(PdfReader(f'pr/body{i}.pdf').pages); mfp=list(PdfReader(f'pr/mf{i}.pdf').pages)
    seq=[PdfReader(f'pr/c{i}.pdf').pages[0]]+mfp+content
    while (len(seq)+1)%4: seq.append(None)
    seq.append(PdfReader(f'pr/k{i}.pdf').pages[0])
    name=f'אור נערב בבהירות - {v} ({pt})'
    sheets=impose(seq,f'pr/{name} - להדפסה.pdf')
    w=PdfWriter()
    for x in seq:
        if x is None: w.add_blank_page(width=480,height=678.96)
        else: w.add_page(x)
    w.write(f'pr/{name} - לקריאה לפי הסדר.pdf')
    print(name,'pages',len(seq),'sheets',sheets,'content',len(content),'mafteach pages',len(mfp))
