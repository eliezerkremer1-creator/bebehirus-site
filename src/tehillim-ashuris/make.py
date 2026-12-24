# תהלים בכתב אשורית – עשרה פרקים. הרצה: python3 make.py
import pickle,re,base64,sys
from playwright.sync_api import sync_playwright
tn=pickle.load(open('/home/claude/chk/tn.pkl','rb'))
PER=['א','טו','כג','ק','קיז','קכא','קכו','קכח','קלג','קנ']
def clean(v):
    v=v.replace('־',' ')
    v=re.sub(r'[\u0591-\u05C7]','',v)          # ניקוד וטעמים
    v=re.sub(r'[׃׀\[\]\(\)]','',v)
    v=re.sub(r'\{[^}]*\}','',v)
    return re.sub(r'\s+',' ',v).strip()
def gem(s):
    vals=dict(zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
    return sum(vals[c] for c in s)
blocks=[]
for p in PER:
    ps=sorted([k for k in tn if k[0]=='תהלים' and k[1]==p], key=lambda k: gem(k[2]))
    assert ps, p
    txt=' '.join(clean(tn[k]) for k in ps)
    assert re.fullmatch(r'[א-ת ]+',txt), set(re.sub(r'[א-ת ]','',txt))
    blocks.append((p,len(ps),txt))
    print(p,len(ps),len(txt.split()))
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
stam=b64('/home/claude/ashuris/dl/StamAshkenazCLM.ttf')
fr=b64('/home/claude/vy/package/files/frank-ruhl-libre-hebrew-700-normal.woff2')
secs=''.join(f'<section><h2>תהלים · פרק {p}</h2><div class="k">{t}</div></section>' for p,n,t in blocks)
html=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:ST;src:url(data:font/ttf;base64,{stam}) format('truetype')}}
@font-face{{font-family:FR;src:url(data:font/woff2;base64,{fr}) format('woff2');font-weight:700}}
@page{{size:A4;margin:16mm 20mm}}
body{{margin:0;direction:rtl}}
section{{break-inside:avoid;margin:0 0 9mm}}
h2{{font-family:FR;font-size:11pt;color:#444;margin:0 0 2.5mm;border-bottom:.5pt solid #999;padding-bottom:1mm}}
.k{{font-family:ST;font-size:25pt;line-height:1.62;text-align:justify;text-align-last:right;word-spacing:.12em;color:#000}}
</style></head><body>{secs}</body></html>'''
open('tehillim.html','w',encoding='utf8').write(html)
out=sys.argv[1] if len(sys.argv)>1 else 'תהלים בכתב אשורית - עשרה פרקים.pdf'
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':794,'height':1123}); pg.goto('file:///home/claude/ashuris/work/tehillim.html'); pg.wait_for_timeout(600)
    pg.pdf(path=out,format='A4',print_background=False,prefer_css_page_size=True)
    pg.screenshot(path='shot.png',clip={'x':0,'y':0,'width':794,'height':1123}); b.close()
