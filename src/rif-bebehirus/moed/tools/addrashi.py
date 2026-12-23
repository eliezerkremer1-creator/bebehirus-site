import fitz,re,sys,os
FD='/home/claude/er/fonts/'
RS=fitz.Font(fontfile=FD+'rashi400.ttf'); F7=fitz.Font(fontfile=FD+'frl700.ttf')
D4=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'); D7=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
SWAP={'(':')',')':'(','[':']',']':'['}
XR,XL,SZ,LEAD=532.6,63.0,9.5,13.3
def isheb(c): return '\u05d0'<=c<='\u05ea' or (c in '"\'' and RS.has_glyph(ord(c)))
def runs(word,dh=False):
    out=[];cur='';cf=None
    for ch in word:
        f='h' if ('\u05d0'<=ch<='\u05ea') else 'd'
        if f!=cf and cur: out.append((cf,cur));cur=''
        cf=f;cur+=ch
    if cur: out.append((cf,cur))
    return [(((F7 if dh else RS) if f=='h' else (D7 if dh else D4)),t) for f,t in out]
def ww(word,dh=False): return sum(f.text_length(t,fontsize=SZ) for f,t in runs(word,dh))
def spans(page): return [s for b in page.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
def find(doc,key,nth=0):
    hits=[]
    for p in doc:
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans'])
                if (t.strip()==key[1:] if key.startswith('=') else key in t) and any(abs(s['size']-13.2)<0.2 for s in l['spans']) and l['bbox'][3]<700: hits.append((p.number,l))
    return hits[nth] if len(hits)>nth else None
def layout(dh,text,star):
    starw=D7.text_length(star,fontsize=SZ); dhx=XR-starw-2.6
    toks=text.split(); spw=RS.text_length(' ',fontsize=SZ)
    first_right=dhx-sum(ww(w,True) for w in dh.split())-F7.text_length(' ',fontsize=SZ)*(len(dh.split())-1)-D7.text_length('.',fontsize=SZ)-spw
    lines=[];cur=[];cw=0;avail=first_right-XL
    for t in toks:
        w=ww(t)
        if cur and cw+spw+w>avail: lines.append(cur);cur=[];cw=0;avail=XR-XL
        cw+=(spw if cur else 0)+w; cur.append(t)
    lines.append(cur); return lines,starw,dhx,spw
def add(doc,notes,maxbot=791.5,mingap=12.0,dmax=1.3,verbose=True):
    """notes: list of (key,word,dh,text[,nth]) all on the same page"""
    hs=[find(doc,nt[0],nt[4] if len(nt)>4 else 0) for nt in notes]
    if any(h is None for h in hs): return None
    pno=hs[0][0]; assert all(h[0]==pno for h in hs),('different pages',[h[0]+1 for h in hs])
    page=doc[pno]; marks=[]
    for (key,word,dh,text,*_),(_,line) in zip(notes,hs):
        base=[s for s in line['spans'] if abs(s['size']-13.2)<0.2][0]['origin'][1]
        lr=fitz.Rect(line['bbox']); lr.y0-=1; lr.y1+=1
        rr=page.search_for(word,clip=lr); assert rr,('word not found',word)
        marks.append((sorted(rr,key=lambda r:-r.x0)[0].x0,base))
    sp=spans(page)
    rifbot=max(s['bbox'][3] for s in sp if s['size']>13 and 66<s['bbox'][1]<790)
    rash=[s for s in sp if abs(s['size']-9.5)<0.06 and s['bbox'][1]>rifbot-2 and 'Rashi' in s['font']]
    yb=max(round(s['origin'][1],1) for s in rash)
    allb=sorted(round(s['origin'][1],1) for s in sp if s['size']<11 and rifbot-1<s['bbox'][1]<795 and s['text'].strip())
    ys=[]
    for v in allb:
        if not ys or v-ys[-1]>6: ys.append(v)
    L=len(ys)
    low=[x['rect'].y0 for x in page.get_drawings() if x['rect'].width>300 and x['rect'].y0>rifbot-3]+[s['bbox'][1] for s in sp if s['size']<11 and s['bbox'][1]>rifbot-1 and s['bbox'][1]<800]
    gap=min(low)-rifbot
    stars=['*','**','***']; lay=[layout(nt[2],nt[3],stars[i]) for i,nt in enumerate(notes)]
    n=sum(len(l[0]) for l in lay)
    need=yb+n*LEAD+3.6-maxbot
    U=0.0; dl=0.0
    if need>0:
        U=min(need,max(0.0,gap-mingap)); rest=need-U
        if rest>0: dl=rest/(L-1+n)
    if verbose: print(f'   page {pno+1} gap {gap:.0f} yb {yb:.1f} L {L} notes-lines {n} need {need:.1f} U {U:.1f} dl {dl:.2f}')
    assert dl<=dmax,('no room',need,U,dl)
    W,H=page.rect.width,page.rect.height
    if U>0 or dl>0:
        src=fitz.open(); src.insert_pdf(doc,from_page=pno,to_page=pno)
        doc.delete_page(pno); page=doc.new_page(pno,width=W,height=H)
        Yt=rifbot+1.0; bands=[(0,Yt,0.0)]
        if dl>0:
            bands.append((Yt,ys[0]+3.4,-U))
            for i in range(1,L): bands.append((ys[i-1]+3.4,ys[i]+3.4,-U-i*dl))
            bands.append((ys[-1]+3.4,800,-U-(L-1)*dl))
        else: bands.append((Yt,800,-U))
        bands.append((800,H,0.0))
        for a,b,dy in bands:
            page.show_pdf_page(fitz.Rect(0,a+dy,W,b+dy),src,0,clip=fitz.Rect(0,a,W,b))
    tw=fitz.TextWriter(page.rect); lead=LEAD-dl
    y=yb-U-(L-1)*dl
    for i,(nt,(lines,starw,dhx,spw)) in enumerate(zip(notes,lay)):
        star=stars[i]; wx,base=marks[i]
        mw=D4.text_length(star,fontsize=7.0); tw.append((wx-mw+0.3,base-3.7),star,font=D4,fontsize=7.0)
        y+=lead; tw.append((XR-starw,y),star,font=D7,fontsize=SZ)
        x=dhx
        def put(word,dhf):
            nonlocal x
            for f,t in runs(word,dhf):
                vis=''.join(SWAP.get(c,c) for c in reversed(t)); wd=f.text_length(t,fontsize=SZ); x-=wd; tw.append((x,y),vis,font=f,fontsize=SZ)
        for j,w in enumerate(nt[2].split()):
            if j: x-=F7.text_length(' ',fontsize=SZ)
            put(w,True)
        dw=D7.text_length('.',fontsize=SZ); x-=dw; tw.append((x,y),'.',font=D7,fontsize=SZ); x-=spw
        for li,ln in enumerate(lines):
            if li>0: y+=lead; x=XR
            gapw=spw
            if li<len(lines)-1 and len(ln)>1:
                tot=sum(ww(t) for t in ln); gapw=((x-XL)-tot)/(len(ln)-1)
            for t in ln: put(t,False); x-=gapw
    tw.write_text(page,color=(0,0,0))
    return pno+1,n,round(U,1),round(dl,2)
