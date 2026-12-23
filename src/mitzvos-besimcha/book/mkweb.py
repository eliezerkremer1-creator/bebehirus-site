# mkweb.py LO HI PARTNAME TITLE
import re,os,sys,datetime
from PIL import Image
LO,HI,P,TITLE=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
os.system(f'python3 build_web.py {LO} {HI} >/dev/null 2>&1')
h=open('book_web.html').read()
style=re.search(r'<style>(.*)</style>',h,re.S).group(1)
body=re.search(r'<body>(.*)</body>',h,re.S).group(1)
src=open('mkart.py').read()
# reuse style transforms from mkart
style=re.sub(r'@font-face\{[^}]*\}','',style).replace('@page{size:A4;margin:0}','')
style=style.replace('body{direction:rtl;font-family:Frank,serif;color:#1f2a44}',
 "body{direction:rtl;font-family:'Frank Ruhl Libre',Frank,'David',serif;color:#1f2a44;background:#d9d2c0;padding-block:24px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}")
style=style.replace('.page{width:210mm;height:297mm;padding:14mm 15mm 16mm;position:relative;page-break-after:always;overflow:hidden;background:#fbf6ea}',
 '.page{width:100%;max-width:210mm;aspect-ratio:210/297;margin:0 auto 24px;padding:14mm 15mm 16mm;position:relative;overflow:hidden;background:#fbf6ea;box-shadow:0 2px 10px rgba(40,30,10,.25)}')
style+=src.split("style+='''")[1].split("'''")[0]
od=f'web_{P}';os.makedirs(od+'/i',exist_ok=True)
def emb(m):
    f=m.group(1);dst=f'{od}/i/{f}'
    if not os.path.exists(dst) or os.path.getmtime(dst)<os.path.getmtime('img/'+f):
        im=Image.open('img/'+f).convert('RGB');im.thumbnail((820,820));im.save(dst,'JPEG',quality=68)
    return f'src="i/{f}" loading="lazy"'
body=re.sub(r'src="img/([^"]+)"',emb,body)
have=sum(1 for n in range(1,614) for x in 'ab' if os.path.exists(f'img/{n}{x}.jpg'))
last=0
for n in range(1,614):
    if n==35 or all(os.path.exists(f'img/{n}{x}.jpg') for x in 'ab'): last=n
    else: break
ts=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=2)).strftime('%d/%m %H:%M')
links=open('links.txt').read() if os.path.exists('links.txt') else ''
banner=f'<div style="max-width:210mm;margin:0 auto 20px;background:#1f2a44;color:#fbf6ea;border-radius:10px;padding:14px 18px;font-family:Heebo,sans-serif;text-align:center;line-height:1.7"><b style="font-size:1.3rem">{TITLE}</b><br>מצב התמונות בכל הספר: <b>{have}</b> מתוך 1226 · מוכנות ברצף עד מצוה <b>{last}</b><br><span style="opacity:.75;font-size:.9rem">עודכן: {ts} · הדף מתעדכן תוך כדי העבודה</span>{links}</div>'
out=f'''<title>מצוות בשמחה</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;700;900&family=Heebo:wght@400;700&display=swap">
<style>:root{{color-scheme:light}}{style}</style>
{banner}{body}'''
open(f'{od}/index.html','w').write(out)
print(P,len(out)/1e6,'MB html',len(os.listdir(od+'/i')),'imgs',have,last)
