import re,asyncio,json
from playwright.async_api import async_playwright
p=open('out.html',encoding='utf8').read()
F='file:///home/claude/work/pr/node_modules/@fontsource/'
ff=''.join(f'@font-face{{font-family:"{n}";font-weight:{w};src:url({F}{d}/files/{d}-hebrew-{w}-normal.woff2) format("woff2")}}' for n,d,ws in [('Frank Ruhl Libre','frank-ruhl-libre',[400,500,700]),('Heebo','heebo',[400,700])] for w in ws)
css=ff+''':root{--bg:#fff!important;--fg:#000;--ac:#333;--ln:#999;--hb:transparent}
html,body,main,section.sheet{background:#fff!important;box-shadow:none!important}
section.sheet{margin:0!important;border:none!important;border-radius:0!important;break-after:page;page-break-after:always}
main{padding:0!important;margin:0!important}
h3,.box,.tag{background:none!important}.tag{color:#000!important;border:1px solid #777}
.tr,.hgn,.box,h3,.tag,.mmn,h3.mmh small{font-family:Heebo,Arial,sans-serif!important}.tr,.hgn{opacity:1!important;color:#222}
#pbtn{display:none!important}.bm{background:none!important;outline:none!important}
@page{size:640px 905px;margin:0}'''
p=re.sub(r'<link href="https://fonts.googleapis[^>]+>','',p)
p=p.replace('</head>','<style>'+css+'</style></head>')
assert 'cw*1.46' in p; p=p.replace('cw*1.46','cw*1.4142')
open('pr/print.html','w',encoding='utf8').write(p)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':656,'height':905})
        await pg.emulate_media(media='print',color_scheme='light')
        await pg.goto('file:///home/claude/work/pr/print.html'); await pg.wait_for_timeout(5000)
        info=await pg.evaluate("""()=>{const S=[...document.querySelectorAll('section.sheet')];const ix=id=>{const e=document.getElementById(id);return e?S.indexOf(e.closest('section.sheet')):-1};
          return {n:S.length,h:S[0].getBoundingClientRect().height,w:S[0].getBoundingClientRect().width,ids:Object.fromEntries(['p1','c1','p2','mm2','p3','mm3','p4','p5','mm5','mf'].map(i=>[i,ix(i)]))}}""")
        print(info); json.dump(info,open('pr/info.json','w'))
        await pg.pdf(path='pr/all.pdf',prefer_css_page_size=True,print_background=False)
        for i in [0,2,info['ids']['p3']+1,info['ids']['mf']]:
            await pg.locator('section.sheet').nth(i).screenshot(path=f'pr/s{i}.png')
        await b.close()
asyncio.run(main())
