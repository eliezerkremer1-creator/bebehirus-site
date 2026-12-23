import os
import re,sys
from playwright.sync_api import sync_playwright
from pypdf import PdfReader,PdfWriter
n,Km,title=sys.argv[1],int(sys.argv[2]),sys.argv[3]; K=Km+1
D='/home/claude/tur/build/'
GV={c:v for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]}
def heb(x):
    out=''
    for v,c in sorted(((v,c) for c,v in GV.items()),reverse=True):
        while x>=v:
            if x in (15,16): out+='ט'+('ו' if x==15 else 'ז'); x=0; break
            out+=c; x-=v
    return out+'׳' if len(out)==1 else out[:-1]+'״'+out[-1]
h=open(D+f'{n}/{n}.html').read(); c=[1]
def r(m):
    c[0]+=1; return f'class="num">{heb(c[0]+K)}<'
h=re.sub(r'class="num">[^<]*<',r,h)
i=h.index('<div class="page content')
mail='''<div class="page" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<div style="border:1pt solid #b8962e;padding:10mm 14mm;font-size:15pt;line-height:1.8">להערות ותיקונים,<br>ולקבלת הספר:<br><b dir="ltr" style="font-size:17pt">bebehirus@gmail.com</b></div></div>
'''
h=h[:i]+mail+h[i:]
open(D+f'{n}/{n}_e.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('file://'+D+f'{n}/{n}_e.html'); pg.wait_for_timeout(800)
    pg.pdf(path=D+f'{n}/{n}_e.pdf',prefer_css_page_size=True,print_background=True); b.close()
A=PdfReader(D+f'{n}/{n}_e.pdf').pages; M=PdfReader(D+f'{n}/maf.pdf').pages
assert len(M)==Km,(len(M),Km)
w=PdfWriter(); w.add_page(A[0]); w.add_page(A[1])
for x in M: w.add_page(x)
for x in A[2:]: w.add_page(x)
w.write(D+f'טור שולחן ערוך בבהירות - {os.environ.get("CHELEK","")} {title}.pdf'); print(n,len(w.pages))
