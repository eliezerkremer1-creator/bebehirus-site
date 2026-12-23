import re,sys,json
CFG=json.load(open(sys.argv[2]))
HIL=CFG['hil']
from playwright.sync_api import sync_playwright
src=open('/home/claude/tur/scripts/build.py').read()
exec(src[:src.index('NUMS=')])            # head,p670,back, helpers
INK=re.search(r"INK='''(.*?)'''",src,re.S).group(1)
head=head.replace('</style>','.tur .unit.uc{margin-bottom:0}.page .tur .unit{margin-bottom:.9mm}.page .sabox .unit{margin-bottom:.6mm}.page .tur .unit.uc{margin-bottom:0}.page .tur .unit:last-child,.page .sabox .unit:last-child{margin-bottom:0}'+__import__('os').environ.get('SPREADCSS','')+'.hil{text-align:center;font-weight:700;font-size:13pt;margin:4pt 0 3pt}</style>')
head=head.replace('עם מראי מקומות וביאורים קצרים<br>','<br>עם מראי מקומות וביאורים קצרים על פי הבית יוסף ושאר המפרשים<br>')
head=__import__('re').sub(r'לשון הטור מסודר לפי העניין, ?<br>(.*?)<br>ותחתיו פסק השולחן ערוך והרמ״א','הטור, ותחתיו השולחן ערוך והרמ״א – מסודרים לפי העניין,<br>עם מראי מקומות וביאורים קצרים על פי הבית יוסף ושאר המפרשים',head)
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
            if not cur['groups']:
                if raw.startswith('H1 '): cur['h1']=raw[3:].strip()
                continue
            units=cur['groups'][-1][1]
            if not raw.strip():
                if units[-1]: units.append([])
            elif raw.startswith('L '):
                if units[-1] and sum(len(x) for x in units[-1])>900: units.append([])
                units[-1].append(tur_line(raw[2:]))
            elif raw.startswith('B '): units[-1].append(biur(raw[2:]))
            elif raw.startswith('H1 '): units[-1].append(f'<p class="hil">{raw[3:]}</p>')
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
        g=gs[i]; out=[]
        for u in g[1]:
            if not u: continue
            pcs=[]
            for x in u:
                if x.startswith('<p class="ln"') or not pcs: pcs.append([x])
                else: pcs[-1].append(x)
            for k,pc in enumerate(pcs):
                out.append(('<div class="unit">' if k==len(pcs)-1 else '<div class="unit uc">')+''.join(pc)+'</div>')
        return (labels[i] if g[0] else None, g[0], out)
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
        sach[k].append(list(u[1]))
    if CFG.get('perseif'):
        # one chunk per tur group; each SA seif sits with the first group of that seif
        firstg={}
        for i,g in enumerate(gs):
            if g[0] and g[0] not in firstg: firstg[g[0]]=i
        tch=[({g[0]} if g[0] else set(),[i]) for i,g in enumerate(gs)]
        sach=[[] for _ in tch]
        prevk=0
        for u in sorted(s['sa'],key=lambda z:gem(z[0])):
            if u[0] in firstg: k=firstg[u[0]]
            else:
                sm=[x for x in firstg if gem(x)<gem(u[0])]
                k=firstg[max(sm,key=gem)] if sm else 0
            k=max(k,prevk); prevk=k  # SA seifim stay in numeric order
            sach[k].append((gem(u[0]),list(u[1])))
        sach=[[h for _,h in sorted(x,key=lambda z:z[0])] for x in sach]
    for j,(st,idx) in enumerate(tch):
        cid=len(chunks); items=[]; th=''
        if j==0:
            th=(f'<p class="hil">{s["h1"]}</p>' if s.get('h1') else '')+f'<div class="siman tsub">סימן {s["name"]}</div>'
            ttl=f'סימן {s["name"]}'+(f' – {s["title"]}' if s['title'] else '')
            items.append((f'h{cid}',f'<div class="sahead">{ttl}</div>',s['name']))
        for ui,paras in enumerate(sach[j]):
            for ph in paras: items.append((f'u{cid}_{ui}',ph,s['name']))
        chunks.append({'siman':s['name'],'thead':th,'groups':[gparts(i) for i in idx],'sa_items':items,'id':cid})
# atoms: (chunk, group index, unit html, first-of-chunk)
atoms=[]
for c in chunks:
    first=True
    for gi,(lab,raw,units) in enumerate(c['groups']):
        for u in units:
            atoms.append({'c':c,'gi':gi,'u':u,'first':first}); first=False
def page_html(ats,sas,num):
    names=[]
    for a in ats:
        if a['c']['siman'] not in names: names.append(a['c']['siman'])
    if not names:
        for it in sas:
            if it[2] not in names: names.append(it[2])
    run=('סימן '+names[0]) if len(names)==1 else f'סימנים {names[0]} – {names[-1]}'
    tur='';i=0
    while i<len(ats):
        a=ats[i]; j=i
        while j<len(ats) and ats[j]['c'] is a['c'] and ats[j]['gi']==a['gi']: j+=1
        if a['first']: tur+=a['c']['thead']
        lab,raw,_=a['c']['groups'][a['gi']]
        body=''.join(x['u'] for x in ats[i:j])
        if raw: tur+=f'<div class="grp g{raw}"><div class="brk"></div><div class="glab">שולחן ערוך<br><b>סעיף {lab}</b></div>{body}</div>'
        else: tur+=f'<div class="grp nog">{body}</div>'
        i=j
    sa='';k=0
    while k<len(sas):
        uid=sas[k][0]
        if uid.startswith('h'): sa+=sas[k][1]; k+=1; continue
        m=k
        while m<len(sas) and sas[m][0]==uid: m+=1
        sa+='<div class="unit">'+''.join(x[1] for x in sas[k:m])+'</div>'; k=m
    sabox=f'<div class="bottom"><div class="sabox sa"><div class="sec"><span class="tag sa">שולחן ערוך</span><span class="rule"></span></div>{sa}</div></div>' if sa else '<div class="bottom"></div>'
    tdiv=f'<div class="top"><div class="sec"><span class="tag">טור</span><span class="rule"></span></div><div class="tur">{tur}</div></div>' if tur else '<div class="top"></div>'
    return f'''<div class="page content cont">
  <div class="runhead"><span>טור שולחן ערוך בבהירות</span><span>{HIL} · {run}</span></div>
  {tdiv}
  {sabox}
  <div class="num">{NUMS[num]}</div>
</div>
'''
out=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page()
    def fits(chs,sas):
        open(out,'w').write(head+page_html(chs,sas,0)+'</body></html>')
        pg.goto('file://'+out); pg.wait_for_timeout(120)
        return pg.evaluate("(()=>{const e=document.querySelector('.page.content');const t=e.querySelector('.top').getBoundingClientRect().bottom,b=e.querySelector('.bottom').getBoundingClientRect().top;return e.scrollHeight<=e.clientHeight && b-t>=8})()")
    def maxfit(T,S,new):
        lo,hi=0,len(new)
        while lo<hi:
            mid=(lo+hi+1)//2
            if fits(T,S+new[:mid]): lo=mid
            else: hi=mid-1
        return lo
    pages=[];pending=[];i=0
    while i<len(atoms) or pending:
        T=[];S=[]
        if pending:
            n=maxfit(T,S,pending)
            if n==0: n=1; print('TOO BIG SA', pending[0][2])
            S=pending[:n]; pending=pending[n:]
            if pending: pages.append((T,S)); continue
        while i<len(atoms):
            a=atoms[i]; new=a['c']['sa_items'] if a['first'] else []
            if not fits(T+[a],S):
                if not T and not S: print('TOO BIG',a['c']['siman']); T.append(a); i+=1; pending=list(new)
                break
            if new:
                n=maxfit(T+[a],S,new)
                if n<min(2,len(new)) and (T or S): break
                S=S+new[:n]; pending=new[n:]; T.append(a); i+=1
                if pending: break
            else:
                T.append(a); i+=1
        pages.append((T,S))
    body=''.join(page_html(T,S,i+1) for i,(T,S) in enumerate(pages))
    tail=back[back.index('</body>'):]
    total=1+len(pages); pad=''
    open(out,'w').write(head+body+tail)
    import json as _j
    _j.dump({'pages':[sorted({a['c']['siman'] for a in T}|{x[2] for x in S},key=gem) for T,S in pages],'titles':{s['name']:s['title'] for s in simanim},'h1':{s['name']:s.get('h1') for s in simanim if s.get('h1')},'offset':total+len(pad.split('\n'))-1-len(pages)},open(out.replace('.html','.json'),'w'),ensure_ascii=False)
    print('pages',len(pages),'total',total+len(pad.split('\n'))-1,[sorted({a['c']['siman'] for a in T}|{x[2] for x in S}) for T,S in pages])
    pg.goto('file://'+out); pg.wait_for_timeout(600)
    print(pg.evaluate("[...document.querySelectorAll('.page')].map((e,i)=>e.scrollHeight-e.clientHeight)"))
    pg.pdf(path=out.replace('.html','.pdf'),prefer_css_page_size=True,print_background=True)
    b.close()
