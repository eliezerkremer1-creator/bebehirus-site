import re,sys
from playwright.sync_api import sync_playwright
from pypdf import PdfReader,PdfWriter
sys.argv=[sys.argv[0]]+sys.argv[1:]
n,K,title=sys.argv[1],int(sys.argv[2]),sys.argv[3]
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
open(D+f'{n}/{n}_s.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('file://'+D+f'{n}/{n}_s.html'); pg.wait_for_timeout(800)
    pg.pdf(path=D+f'{n}/{n}_s.pdf',prefer_css_page_size=True,print_background=True); b.close()
A=PdfReader(D+f'{n}/{n}_s.pdf').pages; M=PdfReader(D+f'{n}/maf.pdf').pages
assert len(M)==K,(len(M),K)
w=PdfWriter(); w.add_page(A[0])
for x in M: w.add_page(x)
for x in A[1:]: w.add_page(x)
w.write(D+f'טור שולחן ערוך בבהירות - אורח חיים {title}.pdf'); print(n,len(w.pages))
