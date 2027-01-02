# tries several sizes for every perek, takes the best (fewest pages, then fewest divided mishnayos), prints the PDFs, joins them, and checks the text is complete.
# Usage: python3 layout.py <slug> [perek ...]
import subprocess as S, sys, re, io, os, html, shutil
from concurrent.futures import ThreadPoolExecutor as T
slug=sys.argv[1]; R='/home/claude/mishnah-rav/taharos/'; O=R+slug+'/'
h=io.open(O+'index.html',encoding='utf8').read(); allP=sorted({int(x) for x in re.findall(r'id="p(\d+)"',h)}); Ps=[int(x) for x in sys.argv[2:]] or allP
CH=['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--virtual-time-budget=400000']
def dom(f,prof): return S.run(CH+['--user-data-dir=/tmp/prof'+prof,'--dump-dom','file://'+f],capture_output=True).stdout.decode()
def tr(a):
    P,z=a; import tempfile
    S.run(['python3',R+'tools/make_print.py',slug,str(P),z,'%s'%z],check=True,capture_output=True)
    f=O+'t-p%d-%s.html'%(P,z); d=dom(f,'%d-%s'%(P,z)); os.remove(f); shutil.rmtree('/tmp/prof%d-%s'%(P,z),ignore_errors=True)
    lg=re.search(r'data-log="([^"]*)',d); 
    if not lg or 'ready' not in d: return (P,z,999,999,'FAIL')
    lg=lg.group(1); n=len(re.findall(r'<div class="page',d)); gaps=[int(x) for x in re.findall(r'gap (-?\d+)pc',lg)]
    div=sum(3 if 'both' in x else 1 for x in lg.split(' | ') if ':' in x)
    return (P,z,n,div+(50 if any(g>7 for g in gaps) else 0),lg)
Z=['0.92','0.93','0.935','0.94','0.945','0.95','0.955','0.96']
with T(6) as ex: res=list(ex.map(tr,[(P,z) for P in Ps for z in Z]))
w=lambda t: re.findall(r'[\u05d0-\u05ea"\']+',re.sub(r'[\u0591-\u05c7]','',html.unescape(re.sub(r'<[^>]+>',' ',t))))
for P in Ps:
    c=[r for r in res if r[0]==P]; m=min(r[2] for r in c)
    for b in sorted(c,key=lambda r:(r[2]*4+r[3],-float(r[1]))):
        S.run(['python3',R+'tools/make_print.py',slug,str(P),b[1]],check=True,capture_output=True)
        f=O+'print-p%d.html'%P; pdf=O+'perek%d.pdf'%P
        S.run(CH+['--no-pdf-header-footer','--print-to-pdf='+pdf,'file://'+f],capture_output=True)
        n=int(re.search(r'Pages:\s*(\d+)',S.run(['pdfinfo',pdf],capture_output=True).stdout.decode()).group(1))
        if n==b[2]: break
    d=dom(f,'x'); d=d[d.find('id="out"'):]; d=re.sub(r'<span class="(mk[^"]*|num)">.*?</span>','',d)
    i=h.find('id="p%d-psk"'%P); i=i if i>=0 else h.find('id="p%d-m1"'%P); s=h[i:h.find('id="p%d-rtp"'%P)]
    q=lambda c,x: w(' '.join(re.findall(r'<p class="'+c+r'[^"]*"[^>]*>(.*?)</p>',x,re.S)))
    ok=[q(c,d)==q(c,s) for c in ('rv','guf','pk')]
    print('perek',P,'zoom',b[1],'pages',n,'div',b[3],'text',ok,'|',b[4],flush=True)
S.run(['qpdf','--empty','--pages']+[O+'perek%d.pdf'%P for P in allP]+['--',O+'mishnah-bebehirus-%s.pdf'%slug],check=True)
print(re.search(r'Pages:\s*\d+',S.run(['pdfinfo',O+'mishnah-bebehirus-%s.pdf'%slug],capture_output=True).stdout.decode()).group(0))
