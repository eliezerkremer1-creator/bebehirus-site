import json,re,sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/tur/scripts')
n=sys.argv[1]; K=int(sys.argv[2]) if len(sys.argv)>2 else 0; D='/home/claude/tur/'
cfg=json.load(open(D+f'tmp/cfg_{n}.json')); J=json.load(open(D+f'build/{n}/{n}.json'))
html=open(D+f'build/{n}/{n}.html').read()
head=html[:html.index('<div class="page')]
GV={c:v for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]}
def heb(n):
    out=''
    for v,c in sorted(((v,c) for c,v in GV.items()),reverse=True):
        while n>=v:
            if n in (15,16): out+='ט'+('ו' if n==15 else 'ז'); n=0; break
            out+=c; n-=v
    return out+'׳' if len(out)==1 else out[:-1]+'״'+out[-1]
# order of simanim + H1 headings, scanned from the data files
order=[];h1={};pend=None;cur=None
for f in cfg['files']:
    seen=False
    for raw in open(f):
        raw=raw.rstrip('\n')
        m=re.match(r'#(?:T|SIMAN) (.+)',raw)
        if m:
            cur=m.group(1).strip(); seen=True
            if cur not in order: order.append(cur)
            if pend: h1[cur]=pend; pend=None
            continue
        if raw.startswith('H1 '):
            if seen: h1.setdefault(cur,raw[3:].strip())
            else: pend=raw[3:].strip()
first={}
for i,names in enumerate(J['pages']):
    for s in names: first.setdefault(s,i+2+K)
MID={'תכ״ח'}
EXTRA={'כ״ב':'ברכת שהחיינו על טלית חדשה','כ״ט':'שאין מברכין על חליצת התפילין','תרע״ט':'הדלקת נר חנוכה בערב שבת','תרפ״ג':'גמר ההלל בחנוכה'}
def title(s):
    t=J['titles'].get(s) or EXTRA.get(s) or ''
    return re.sub(r',?\s*ובו .*$','',t).strip()
rows=''
for s in order:
    if s in h1 and s not in MID: rows+=f'<div class="mh">{h1[s]}</div>'
    rows+=f'<div class="me"><span class="ms">{"" if s.startswith("סדר") else s.rstrip("׳")}</span><span class="mt">{s if s.startswith("סדר") else title(s)}</span><span class="md"></span><span class="mp">{heb(first.get(s,0))}</span></div>'
    if s in h1 and s in MID: rows+=f'<div class="mh">{h1[s]}</div>'
missing=[s for s in order if s not in first]
print('missing',missing)
import os
start=int(os.environ.get('MSTART','2')) if len(sys.argv)>2 else len(J['pages'])+2
css='''<style>
.mpage{position:relative;width:210mm;height:297mm;box-sizing:border-box;padding:16mm 15mm 18mm;page-break-after:always;overflow:hidden}
.mtitle{text-align:center;font-weight:700;font-size:17pt;margin:0 0 2mm}
.msub{text-align:center;font-size:10pt;margin:0 0 4mm}
.mcols{display:flex;gap:8mm;height:261mm}
.mpage.first .mcols{height:243mm}
.mcol{flex:1;overflow:hidden}
.mh{font-weight:700;font-size:11.5pt;margin:3.5mm 0 1.2mm;border-bottom:.3pt solid #000;padding-bottom:.6mm}
.me{display:flex;align-items:baseline;font-size:9.6pt;line-height:1.35;margin:.4mm 0}
.ms{font-weight:700;min-width:11mm}
.mt{flex:0 1 auto}
.md{flex:1;border-bottom:.6pt dotted #000;margin:0 1.2mm;min-width:4mm;transform:translateY(-1mm)}
.mp{min-width:7mm;text-align:left}
.mnum{position:absolute;bottom:9mm;left:0;right:0;text-align:center;font-size:10pt}
</style>'''
body=f'<div id="src" style="display:none">{rows}</div><div id="out"></div>'
js='''(start)=>{const heb=%s;
const items=[...document.querySelectorAll('#src>div')];const out=document.getElementById('out');let pn=start,pg,col,ci;
function newpage(first){pg=document.createElement('div');pg.className='mpage';
 if(first){pg.classList.add('first');}
 if(first)pg.innerHTML='<div class="mtitle">מפתח הסימנים</div><div class="msub">%s</div>';
 const cols=document.createElement('div');cols.className='mcols';cols.innerHTML='<div class="mcol"></div><div class="mcol"></div>';pg.appendChild(cols);
 const num=document.createElement('div');num.className='mnum';num.textContent=heb[pn];pn++;pg.appendChild(num);out.appendChild(pg);
 ci=0;col=cols.children[0];}
newpage(true);
for(let k=0;k<items.length;k++){const it=items[k].cloneNode(true);col.appendChild(it);
 let tst=null;if(it.className=='mh'&&items[k+1]){tst=items[k+1].cloneNode(true);col.appendChild(tst);}
 const over=col.scrollHeight>col.clientHeight;if(tst)col.removeChild(tst);
 if(over){col.removeChild(it);
   if(ci==0){ci=1;col=pg.querySelector('.mcols').children[1];}else newpage(false);col.appendChild(it);}
 if(it.className=='mh'&&col.lastChild===it){/* keep heading with next: checked below */}
}
// move orphan headings at column bottom
return pn-start;}'''
HEB=json.dumps({i:heb(i) for i in range(1,700)},ensure_ascii=False)
js=js%(HEB,cfg['simanim'])
mh=head+css+'</head><body>'+body+'</body></html>' if '</head>' not in head else head.replace('</head>',css+'</head>',1)+body+'</body></html>'
open(D+f'build/{n}/maf.html','w').write(mh)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('file://'+D+f'build/{n}/maf.html'); pg.wait_for_timeout(500)
    k=pg.evaluate(js,start); print('mafteach pages',k)
    pg.evaluate("document.getElementById('src').remove()")
    pg.pdf(path=D+f'build/{n}/maf.pdf',prefer_css_page_size=True,print_background=True); b.close()
