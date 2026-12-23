import fitz,re,sys,os
FD='/home/claude/er/fonts/'
F4=fitz.Font(fontfile=FD+'frl400.ttf'); F7=fitz.Font(fontfile=FD+'frl700.ttf')
D4=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'); D7=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
PUN=set('\'"().,:;[]-–')
SWAP={'(':')',')':'(','[':']',']':'['}
XR,XL=532.6,62.7
def runs(word,bold):
    out=[];cur='';cf=None
    for ch in word:
        f='d' if ch in PUN else 'f'
        if f!=cf and cur: out.append((cf,cur));cur=''
        cf=f;cur+=ch
    if cur: out.append((cf,cur))
    return [((D7 if bold else D4) if f=='d' else (F7 if bold else F4),t) for f,t in out]
def wwidth(word,bold,size): return sum(f.text_length(t,fontsize=size) for f,t in runs(word,bold))
def layout(body,ref,first_w,full_w):
    # tokens: (word,bold,size); body may be a list of (text,bold) segments
    if isinstance(body,list):
        toks=[]
        for txt,b in body: toks+=[(w,b,9.0 if b else 9.6) for w in txt.split()]
    else: toks=[(w,False,9.6) for w in body.split()]
    toks+=[(w,True,9.0) for w in ref.split()]
    sp=F4.text_length(' ',fontsize=9.6)
    lines=[];cur=[];curw=0;avail=first_w
    for t in toks:
        w=wwidth(*t)
        if cur and curw+sp+w>avail:
            lines.append((cur,avail)); cur=[];curw=0;avail=full_w
        curw+= (sp if cur else 0)+w; cur.append(t)
    lines.append((cur,avail))
    return lines,sp
def draw_hagaha(page,srcdoc,tagsrc,body,ref,base0,lead=12.95,mark=None):
    """first baseline base0; returns number of lines"""
    tp,trect,tbase=tagsrc
    XB=trect.x0-1.9
    lines,sp=layout(body,ref,XB-XL,XR-XL)
    tw=fitz.TextWriter(page.rect)
    # marker
    m='(*)'; mw=D7.text_length(m,fontsize=9.6); shx=0.0
    if mark:
        pw=D7.text_length('(',fontsize=9.6); lw=F7.text_length(mark,fontsize=9.6); w2=2*pw+lw; shx=max(0.0,w2-mw)
        tw.append((XR-w2,base0),'(',font=D7,fontsize=9.6); tw.append((XR-w2+pw,base0),mark,font=F7,fontsize=9.6); tw.append((XR-pw,base0),')',font=D7,fontsize=9.6)
    else: tw.append((XR-mw,base0),m,font=D7,fontsize=9.6)
    # tag clone
    dy=base0-tbase
    page.show_pdf_page(fitz.Rect(trect.x0-shx,trect.y0+dy,trect.x1-shx,trect.y1+dy),srcdoc,tp,clip=trect)
    for i,(toksl,avail) in enumerate(lines):
        y=base0+i*lead
        xr=(XB-shx) if i==0 else XR
        if i==0: avail=avail-shx
        tot=sum(wwidth(*t) for t in toksl)
        gap=sp
        if len(toksl)>1 and (i<len(lines)-1 or tot+sp*(len(toksl)-1)>avail): gap=(avail-tot)/(len(toksl)-1)
        x=xr
        for (w,bold,size) in toksl:
            for f,t in runs(w,bold):
                vis=''.join(SWAP.get(c,c) for c in reversed(t))
                wd=f.text_length(t,fontsize=size)
                x-=wd
                tw.append((x,y),vis,font=f,fontsize=size)
            x-=gap
    tw.write_text(page,color=(0,0,0))
    return len(lines)
def find_page(doc,key):
    for p in doc:
        if key in p.get_text(): return p.number
    return None
def vline(page,key):
    """find the visual Rif line containing key: returns (baseline, minx)"""
    d=page.get_text('dict'); spans=[]
    for b in d['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']: spans.append(s)
    cand=[s for s in spans if abs(s['size']-13.2)<0.2 and key in s['text']]
    assert len(cand)==1,(key,len(cand))
    s=cand[0]; by=s['origin'][1]; right=s['bbox'][0]>297
    y0,y1=s['bbox'][1],s['bbox'][3]
    same=[t for t in spans if y0<(t['bbox'][1]+t['bbox'][3])/2<y1 and ((t['bbox'][0]>297)==right) and t['bbox'][3]<540]
    return by,min(t['bbox'][0] for t in same),right
def apply(doc,spec,tagsrc_doc,find=None):
    global find_page
    if find: find_page=find
    pno=find_page(doc,spec['pagekey'])
    if pno is None: return None
    src=fitz.open(); src.insert_pdf(doc,from_page=pno,to_page=pno)   # isolated copy of the page
    sp=src[0]
    by,minx,right=vline(sp,spec['linekey'])
    colL=305 if right else XL
    assert minx-colL>14,('no room',minx)
    W,H=sp.rect.width,sp.rect.height
    Ytop,Yc,U,D=spec['Ytop'],spec['Yc'],spec['U'],spec['D']
    doc.delete_page(pno); np=doc.new_page(pno,width=W,height=H)
    def band(y0,y1,dy):
        clip=fitz.Rect(0,y0,W,y1)
        np.show_pdf_page(fitz.Rect(0,y0+dy,W,y1+dy),src,0,clip=clip)
    band(0,Ytop,0); band(Ytop,Yc,-U); band(Yc,800,D); band(800,H,0)
    # rif marker
    tw=fitz.TextWriter(np.rect); m='(*)'; mw=D7.text_length(m,fontsize=8.0); mk=spec.get('mark')
    if mk:
        pw=D7.text_length('(',fontsize=8.0); lw=F7.text_length(mk,fontsize=8.0); x=minx-(2*pw+lw)-0.3
        tw.append((x,by-4.0),'(',font=D7,fontsize=8.0); tw.append((x+pw,by-4.0),mk,font=F7,fontsize=8.0); tw.append((x+pw+lw,by-4.0),')',font=D7,fontsize=8.0)
    else: tw.append((minx-mw-1.0,by-4.0),m,font=D7,fontsize=8.0)
    tw.write_text(np,color=(0,0,0))
    # tag source
    tdoc,tpno,trect,tbase=tagsrc_doc
    n=draw_hagaha(np,tdoc,(tpno,trect,tbase),spec['body'],spec['ref'],spec['base0'],mark=spec.get('mark'))
    if spec.get('rule'):
        y=spec['rule']; np.draw_rect(fitz.Rect(XL,y,XR,y+0.6),color=None,fill=(0,0,0))
    return pno,n

def star_pos(doc,spec,find=None):
    f=find or find_page; pno=f(doc,spec['pagekey'])
    if pno is None: return None
    by,minx,right=vline(doc[pno],spec['linekey'])
    return dict(pno=pno,key=(0 if right else 1,round(by,0),-(minx-6.0)))
