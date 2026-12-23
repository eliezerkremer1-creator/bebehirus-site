import re,io,base64
from PIL import Image
h=open('book.html').read()
style=re.search(r'<style>(.*)</style>',h,re.S).group(1)
body=re.search(r'<body>(.*)</body>',h,re.S).group(1)
style=re.sub(r'@font-face\{[^}]*\}','',style).replace('@page{size:A4;margin:0}','')
style=style.replace('body{direction:rtl;font-family:Frank,serif;color:#1f2a44}',
 "body{direction:rtl;font-family:'Frank Ruhl Libre',Frank,'David',serif;color:#1f2a44;background:#d9d2c0;padding-block:24px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}")
style=style.replace('.page{width:210mm;height:297mm;padding:14mm 15mm 16mm;position:relative;page-break-after:always;overflow:hidden;background:#fbf6ea}',
 '.page{width:100%;max-width:210mm;aspect-ratio:210/297;margin:0 auto 24px;padding:14mm 15mm 16mm;position:relative;overflow:hidden;background:#fbf6ea;box-shadow:0 2px 10px rgba(40,30,10,.25)}')
style+='''
@media (max-width:800px){
 .page{aspect-ratio:auto;padding:9vw 8vw 12vw;margin-bottom:16px}
 .page::before{inset:3vw;border-width:1mm}.page::after{inset:4.4vw}
 .cover{aspect-ratio:210/297;padding:0}
 h2{font-size:7vw}.cover h1{font-size:11vw}.sub{font-size:4.6vw}.feat{font-size:3.4vw}.cpasuk{font-size:4.4vw}
 .pasuk{font-size:4.3vw}h3{font-size:4.2vw}p,li,.qbox p{font-size:4vw}.cap{font-size:3.5vw}
 .r,.src{font-size:3vw}.num,.parsha{font-size:3.4vw}.qh,.halbox h3{font-size:4.6vw}
 .foot{position:static;margin-top:4vw}
 .ctop{padding:12vw 6vw 14vw}.cbot{padding:14vw 6vw 10vw}
}'''
def emb(m):
    im=Image.open('img/'+m.group(1)).convert('RGB'); im.thumbnail((560,560))
    b=io.BytesIO(); im.save(b,'JPEG',quality=55)
    return 'src="data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()+'"'
body=re.sub(r'src="img/([^"]+)"',emb,body)
import os
have=sum(1 for n in range(1,614) for x in 'ab' if os.path.exists(f'img/{n}{x}.jpg'))
both=[n for n in range(1,614) if os.path.exists(f'img/{n}a.jpg') and os.path.exists(f'img/{n}b.jpg')]
last=max(n for n in range(1,614) if all(os.path.exists(f'img/{k}{x}.jpg') for k in range(1,n+1) for x in 'ab' if k!=35)) if both else 0
import datetime
ts=(datetime.datetime.utcnow()+datetime.timedelta(hours=2)).strftime('%d/%m %H:%M')
banner=f'<div style="max-width:210mm;margin:0 auto 20px;background:#1f2a44;color:#fbf6ea;border-radius:10px;padding:14px 18px;font-family:Heebo,sans-serif;text-align:center;line-height:1.6"><b style="font-size:1.25rem">מצב העבודה על התמונות</b><br>תמונות מוכנות: <b>{have}</b> מתוך 1226 &nbsp;·&nbsp; כל התמונות מוכנות ברצף עד מצוה <b>{last}</b><br><span style="opacity:.75;font-size:.9rem">עודכן: {ts} · הדף מתעדכן מדי פעם תוך כדי העבודה</span></div>'
body=banner+body
out=f'''<title>מצוות בשמחה</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@400;700;900&family=Heebo:wght@400;700&display=swap">
<style>:root{{color-scheme:light}}{style}</style>
{body}'''
open('art/index.html','w').write(out); print(len(out)/1e6,'MB')
