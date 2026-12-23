import re,sys,json
CFG=json.load(open(sys.argv[2]))
HIL=CFG['hil']
from playwright.sync_api import sync_playwright
src=open('/home/claude/tur/scripts/build.py').read()
exec(src[:src.index('NUMS=')])            # head,p670,back, helpers
INK=re.search(r"INK='''(.*?)'''",src,re.S).group(1)
head=head.replace('עם מראי מקומות וביאורים קצרים<br>','<br>עם מראי מקומות וביאורים קצרים על פי הבית יוסף ושאר המפרשים<br>')
head=head.replace('סימנים תר״ע – תרע״א',CFG['simanim']).replace('הלכות חנוכה',HIL).replace('סימן תר״ע – דברים האסורים והמותרים בחנוכה',CFG['simanim']).replace('</style>',INK.replace('</style>','.glab sub{font-size:8pt;font-weight:400;vertical-align:baseline;position:relative;top:1.2mm;margin-right:.6mm}\n</style>'),1)
def heb(n):
    out=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v:
            if n in (15,16): out+='ט'+('ו' if n==15 else 'ז'); n=0; break
            out+=c; n-=v
    return out if len(out)==1 else out[:-1]+'״'+out[-1]
class _N:
    def __getitem__(self,i): return heb(i+1)
NUMS=_N()
GV={c:v for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]}
def gem(x): return sum(GV.get(c,0) for c in x)
# ---------- parse into simanim: tur groups (label, html) and SA units (seif, html, head)
simanim=[]   # dict name, title, groups[(label,html)], sa[(seif,html)]
cur=None;mode=None
def new(name):
    global cur
    cur={'name':name,'title':None,'groups':[],'sa':[],'_seif':'א'}; simanim.append(cur)
for f in CFG['files']:
    mode='tur'; pending=None; nextflag=False
    for raw in open(f).read().split('\n')+['']:
        if raw.startswith('#NEXT'): nextflag=True; continue
        if raw.startswith('#SIMAN'): new(raw[6:].strip()); continue
        if raw.startswith('#T '): new(raw[3:].strip()); mode='tur'; continue
        if raw.startswith('#RUN'): continue
        if raw.startswith('#PAGE'): mode='tur'; continue
        if raw.startswith('#G'):
            g=raw[2:].strip(); cur['groups'].append([None if g=='-' else g,[[]]]); continue
        if raw.startswith('#SA'): mode='sa'; sa_s=None; fresh=True; continue
        if mode=='tur':
            if not cur['groups']: continue
            units=cur['groups'][-1][1]
            if not raw.strip():
                if units[-1]: units.append([])
            elif raw.startswith('L '): units[-1].append(tur_line(raw[2:]))
            elif raw.startswith('B '): units[-1].append(biur(raw[2:]))
        else:
            if raw.startswith('H '):
                t=raw[2:]; m=re.match(r'סימן (\S+)(?: – (.*))?$',t)
                if m:
                    sa_s=next(s for s in simanim if s['name']==m.group(1)); sa_s['title']=m.group(2)
                else:
                    sa_s=sa_s or cur
                    # H without name: belongs to the siman whose SA is still empty in this file block
                    cand=[s for s in simanim if s['title'] is None and not s['sa']]
                    sa_s=cand[0] if cand else cur; sa_s['title']=t
                sa_s['sa'].append(['א',[]]); fresh=False; continue
            if sa_s is None:
                sa_s=[s for s in simanim if s['groups']][-1] if False else cur
            tgt=sa_s
            if not raw.strip():
                if tgt['sa'] and tgt['sa'][-1][1]: tgt['sa'].append([tgt['sa'][-1][0],[]])
                continue
            if not tgt['sa']: tgt['sa'].append(['א',[]])
            if fresh:
                fresh=False
                if tgt['sa'][-1][1]: tgt['sa'].append([tgt['sa'][-1][0],[]])
            u=tgt['sa'][-1]
            if raw.startswith('S '):
                m=re.match(r'\(([^)]+)\) (.*)',raw[2:]); u[0]=m.group(1)
                if nextflag: u.append('next'); nextflag=False
                u[1].append(f'<p class="ln"><span class="seif">({m.group(1)})</span> {brk(m.group(2))}</p>')
            elif raw.startswith('L '): u[1].append(f'<p class="ln">{brk(raw[2:])}</p>')
            elif raw.startswith('R '):
                t=brk(raw[2:]); t=re.sub(r'^הגה:',r'<span class="hg">הגה:</span>',t); u[1].append(f'<p class="rema">{t}</p>')
# ---------- chunks
chunks=[]
for s in simanim:
    s['sa']=[u for u in s['sa'] if u[1]]
    gs=s['groups']
    # numbering of repeated seifim
    cnt={}; 
    for g in gs:
        if g[0]: cnt[g[0]]=cnt.get(g[0],0)+1
    seen={}
    labels=[]
    for g in gs:
        if g[0] and cnt[g[0]]>1:
            seen[g[0]]=seen.get(g[0],0)+1; labels.append(f'{g[0]}<sub>{seen[g[0]]}</sub>')
        else: labels.append(g[0])
    def gparts(i):
        g=gs[i]; return (labels[i] if g[0] else None, g[0], ['<div class="unit">'+''.join(u)+'</div>' for u in g[1] if u])
    # split tur groups into chunks
    tch=[];curset=set();curidx=[]
    for i,g in enumerate(gs):
        curidx.append(i)
        if g[0]: curset.add(g[0])
        later={x[0] for x in gs[i+1:] if x[0]}
        nxt_nog = i+1<len(gs) and gs[i+1][0] is None
        if not (curset & later) and not nxt_nog and curset:
            tch.append((set(curset),list(curidx))); curset=set();curidx=[]
    if curidx:
        if tch: tch[-1]=(tch[-1][0]|curset,tch[-1][1]+curidx)
        else: tch.append((curset,curidx))
    order='אבגדהוזחטי'
    sach=[[] for _ in tch]
    for u in s['sa']:
        k=None
        for j,(st,_) in enumerate(tch):
            if u[0] in st: k=j
        if k is None:
            k=0
            for j,(st,_) in enumerate(tch):
                if any(gem(x)<gem(u[0]) for x in st): k=j
        if len(u)>2 and k+1<len(tch): k+=1
        sach[k].append('<div class="unit">'+''.join(u[1])+'</div>')
    if CFG.get('perseif'):
        # one chunk per tur group; each SA seif sits with the first group of that seif
        firstg={}
        for i,g in enumerate(gs):
            if g[0] and g[0] not in firstg: firstg[g[0]]=i
        tch=[({g[0]} if g[0] else set(),[i]) for i,g in enumerate(gs)]
        sach=[[] for _ in tch]
        for u in s['sa']:
            if u[0] in firstg: k=firstg[u[0]]
            else:
                sm=[x for x in firstg if gem(x)<gem(u[0])]
                k=firstg[max(sm,key=gem)] if sm else 0
            sach[k].append((gem(u[0]),'<div class="unit">'+''.join(u[1])+'</div>'))
        sach=[[h for _,h in sorted(x,key=lambda z:z[0])] for x in sach]
    for j,(st,idx) in enumerate(tch):
        a=''.join(sach[j]); th=''
        if j==0:
            th=f'<div class="siman tsub">סימן {s["name"]}</div>'
            ttl=f'סימן {s["name"]}'+(f' – {s["title"]}' if s['title'] else '')
            a=f'<div class="sahead">{ttl}</div>'+a
        chunks.append({'siman':s['name'],'thead':th,'groups':[gparts(i) for i in idx],'sa':a,'id':len(chunks)})
# atoms: (chunk, group index, unit html, first-of-chunk)
atoms=[]
for c in chunks:
    first=True
    for gi,(lab,raw,units) in enumerate(c['groups']):
        for u in units:
            atoms.append({'c':c,'gi':gi,'u':u,'first':first}); first=False
def page_html(ats,num):
    names=[]
    for a in ats:
        if a['c']['siman'] not in names: names.append(a['c']['siman'])
    run=('סימן '+names[0]) if len(names)==1 else f'סימנים {names[0]} – {names[-1]}'
    tur='';sa='';i=0
    while i<len(ats):
        a=ats[i]; j=i
        while j<len(ats) and ats[j]['c'] is a['c'] and ats[j]['gi']==a['gi']: j+=1
        if a['first']: tur+=a['c']['thead']; sa+=a['c']['sa']
        lab,raw,_=a['c']['groups'][a['gi']]
        body=''.join(x['u'] for x in ats[i:j])
        if raw: tur+=f'<div class="grp g{raw}"><div class="brk"></div><div class="glab">שולחן ערוך<br><b>סעיף {lab}</b></div>{body}</div>'
        else: tur+=f'<div class="grp nog">{body}</div>'
        i=j
    sabox=f'<div class="bottom"><div class="sabox sa"><div class="sec"><span class="tag sa">שולחן ערוך</span><span class="rule"></span></div>{sa}</div></div>' if sa else '<div class="bottom"></div>'
    return f'''<div class="page content cont">
  <div class="runhead"><span>טור שולחן ערוך בבהירות</span><span>{HIL} · {run}</span></div>
  <div class="top"><div class="sec"><span class="tag">טור</span><span class="rule"></span></div>
  <div class="tur">{tur}</div></div>
  {sabox}
  <div class="num">{NUMS[num]}</div>
</div>
'''
out=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page()
    def fits(chs):
        open(out,'w').write(head+page_html(chs,0)+'</body></html>')
        pg.goto('file://'+out); pg.wait_for_timeout(150)
        return pg.evaluate("(()=>{const e=document.querySelector('.page.content');const t=e.querySelector('.top').getBoundingClientRect().bottom,b=e.querySelector('.bottom').getBoundingClientRect().top;return e.scrollHeight<=e.clientHeight && b-t>=8})()")
    pages=[];curp=[]
    for at in atoms:
        if curp and not fits(curp+[at]): pages.append(curp); curp=[at]
        else: curp.append(at)
        if len(curp)==1 and not fits(curp): print('TOO BIG',at['c']['siman'])
    if curp: pages.append(curp)
    body=''.join(page_html(chs,i+1) for i,chs in enumerate(pages))
    tail=back[back.index('</body>'):]
    total=1+len(pages); pad=''
    open(out,'w').write(head+body+tail)
    print('pages',len(pages),'total',total+len(pad.split('\n'))-1,[sorted({a['c']['siman'] for a in chs}) for chs in pages])
    pg.goto('file://'+out); pg.wait_for_timeout(600)
    print(pg.evaluate("[...document.querySelectorAll('.page')].map((e,i)=>e.scrollHeight-e.clientHeight)"))
    pg.pdf(path=out.replace('.html','.pdf'),prefer_css_page_size=True,print_background=True)
    b.close()
