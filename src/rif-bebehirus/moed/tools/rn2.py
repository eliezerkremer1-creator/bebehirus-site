import fitz,re,sys,os,collections
sys.path.insert(0,'/home/claude/er')
import renum as R, addrashi as AR
D4,D7,F7,RS=AR.D4,AR.D7,AR.F7,AR.RS
SZ,LEAD,XR,XL=9.5,13.3,532.6,63.0
THR=275.0
def locate(doc,notes):
    """notes: list of dict(key,word,dh,text,nth). adds page,base,wx,poskey,lineleft"""
    out=[]
    for nt in notes:
        h=AR.find(doc,nt['key'],nt.get('nth',0))
        if not h: continue
        pno,line=h; page=doc[pno]
        base=[s for s in line['spans'] if abs(s['size']-13.2)<0.2][0]['origin'][1]
        lr=fitz.Rect(line['bbox']); lr.y0-=1; lr.y1+=1
        rr=page.search_for(nt['word'],clip=lr); assert rr,('word not found',nt['word'])
        rs=sorted(rr,key=lambda r:-r.x1); wx=rs[0].x0
        for r in rs[1:]:
            if r.x1>=wx-1.2 and abs(r.y0-rs[0].y0)<3: wx=min(wx,r.x0)
        col=0 if wx>THR else 1
        n=dict(nt); n.update(pno=pno,base=base,wx=wx,col=col,poskey=(col,round(base-3.7,0),-(wx-2)))
        out.append(n)
    return out
def plan(doc,notes):
    info=R.scan(doc); pp,probs=R.perakim(info); assert not probs,probs
    for n in notes:
        pg=info[n['pno']]; ms=pg['markers']
        if ms:
            prk=ms[0]['prk']; before=[m['n'] for m in ms if m['key']<n['poskey']]
            pred=max(before) if before else min(m['n'] for m in ms)-1
        else:
            j=n['pno']-1
            while j>=0 and not info[j]['markers']: j-=1
            prk=info[j]['markers'][0]['prk']; pred=info[j]['markers'][-1]['n']
        n['prk']=prk; n['pred']=pred
    notes.sort(key=lambda n:(n['prk'],n['pred'],n['poskey']))
    cnt=collections.Counter()
    for n in notes:
        n['num']=n['pred']+1+cnt[n['prk']]; cnt[n['prk']]+=1
    def shift(prk,old): return sum(1 for n in notes if n['prk']==prk and n['pred']<old)
    return info,pp,shift
def draw_num(page,text,right,y,font,size,maxw=None):
    w=font.text_length(text,fontsize=size); tw=fitz.TextWriter(page.rect); tw.append((right-w,y),text,font=font,fontsize=size)
    if maxw is not None and w>maxw:
        tw.write_text(page,color=(0,0,0),morph=(fitz.Point(right,y),fitz.Matrix(maxw/w,1)))
    else: tw.write_text(page,color=(0,0,0))
def renumber(doc,info,pp,shift):
    nch=0; squeezed=[]
    for i,pg in enumerate(info):
        if not pg['markers'] and not pg['labels']: continue
        page=doc[pg['pno']]; todo=[]
        prk_here=pp.get(pg['pno'])
        mnums={m['n'] for m in pg['markers']}
        # previous marker page perek
        j=i-1
        while j>=0 and not info[j]['markers']: j-=1
        prk_prev=info[j]['markers'][0]['prk'] if j>=0 else None
        sl=R.page_spans(page)
        for m in pg['markers']:
            sh=shift(m['prk'],m['n'])
            if sh:
                bb=m['bbox']; font=D7 if m['bold'] else D4
                oldw=bb[2]-bb[0]
                # neighbour to the left on same line
                left=[s['bbox'][2] for s,l in sl if s['text'].strip() and s['size']<16 and s['bbox'][2]<=bb[0]+0.6 and s['bbox'][1]<pg['rifbot'] and (m['org'][1]+3.7)-11<(s['bbox'][1]+s['bbox'][3])/2<(m['org'][1]+3.7)+3 and (s['bbox'][0]>283)==(bb[0]>283)]
                gap=bb[0]-max(left) if left else 99
                todo.append(('m',m,str(m['n']+sh),font,7.5,bb[2],m['org'][1],oldw+max(gap-1.0,0),2.7))
        for l in pg['labels']:
            prk=prk_here if (l['n'] in mnums or prk_prev is None) else prk_prev
            if prk is None: continue
            sh=shift(prk,l['n'])
            if sh:
                bb=l['bbox']; todo.append(('l',l,str(l['n']+sh),D7,9.5,XR,l['org'][1],(bb[2]-bb[0])+1.4,3.4))
        if not todo: continue
        for kind,o,txt,font,size,right,y,maxw,mid in todo:
            bb=o['bbox']; page.add_redact_annot(fitz.Rect(bb[0]+0.3,y-mid-1.2,bb[2]-0.3,y-mid+1.2),fill=None)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        left={(round(s['origin'][0],1),round(s['origin'][1],1)) for s,l in R.page_spans(page) if re.fullmatch(r'\s*\d+\s*',s['text'])}
        wide=[]
        for kind,o,txt,font,size,right,y,maxw,mid in todo:
            bb=o['bbox']
            if (round(o['org'][0],1),round(o['org'][1],1)) in left:
                page.draw_rect(fitz.Rect(bb[0]-0.2,y-size*0.78,bb[2]+0.2,y+0.6),color=None,fill=(1,1,1))
            w=font.text_length(txt,fontsize=size)
            if w>maxw+0.01: wide.append((kind,o,txt,font,size,right,y,maxw,mid,w))
            else: draw_num(page,txt,right,y,font,size,None)
            nch+=1
        if wide:
            for kind,o,txt,font,size,right,y,maxw,mid,w in wide:
                src=fitz.open(); src.insert_pdf(doc,from_page=pg['pno'],to_page=pg['pno'])
                sl2=[s for s,l in R.page_spans(page)]
                bb=o['bbox']; x_r=bb[0]-0.15; oldw=bb[2]-bb[0]; dx=w-oldw
                if kind=='m':
                    base=y+3.7; col0=bb[0]>283
                    row=[s for s in sl2 if s['text'].strip() and s['size']<16 and s['bbox'][2]<=bb[0]+0.6 and s['bbox'][1]<pg['rifbot'] and base-11<(s['bbox'][1]+s['bbox'][3])/2<base+3 and (s['bbox'][0]>283)==col0]
                    lim=(293.5 if col0 else 46.0)-8.0; y0,y1=base-13.6,base+5.4
                else:
                    row=[s for s in sl2 if s['text'].strip() and s['bbox'][2]<=bb[0]+0.6 and abs(s['origin'][1]-y)<1.5 and s['size']<11]
                    lim=XL-1.5; y0,y1=y-9.7,y+3.3
                ll=min([s['bbox'][0] for s in row] or [x_r]); slack=ll-lim
                sh=min(dx,max(0.0,slack)) if row else dx
                if row and sh>0.05:
                    Rr=fitz.Rect(ll-1.0,y0,x_r,y1)
                    ym=(base-3.5) if kind=='m' else (y-3.0)
                    page.add_redact_annot(fitz.Rect(Rr.x0,ym-2.5,Rr.x1,ym+2.5),fill=None)
                    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
                    page.draw_rect(Rr,color=None,fill=(1,1,1))
                    page.show_pdf_page(fitz.Rect(Rr.x0-sh,Rr.y0,Rr.x1-sh,Rr.y1),src,0,clip=Rr)
                avail=oldw+sh+(0.0 if row else 99)
                if w>avail+0.3:
                    squeezed.append((pg['pno']+1,kind,txt,round(avail/w,2))); draw_num(page,txt,right,y,font,size,avail)
                else: draw_num(page,txt,right,y,font,size,None)
    return nch,squeezed
def add_notes(doc,group,maxbot=791.5,mingap=12.0,dmax=1.3,verbose=False):
    """group: located+planned notes on one page"""
    pno=group[0]['pno']; page=doc[pno]; group=sorted(group,key=lambda n:n['num'])
    sl=R.page_spans(page); sp=[s for s,l in sl]
    rifbot=max(s['bbox'][3] for s in sp if s['size']>13 and 66<s['bbox'][1]<790)
    rash=[s for s in sp if abs(s['size']-9.5)<0.06 and s['bbox'][1]>rifbot-2 and 'Rashi' in s['font']]
    rtop=min(s['origin'][1] for s in rash)-0.6
    allb=sorted(round(s['origin'][1],1) for s in sp if s['size']<11 and rifbot-1<s['bbox'][1]<795 and s['text'].strip())
    ys=[]
    for v in allb:
        if not ys or v-ys[-1]>6: ys.append(v)
    L=len(ys); ridx=[i for i,v in enumerate(ys) if v>=rtop]
    labels=sorted([(round(s['origin'][1],1),int(s['text'])) for s in sp if s['font'].startswith('DejaVu') and 'Bold' in s['font'] and abs(s['size']-9.5)<0.1 and s['bbox'][2]>529 and rifbot-2<s['bbox'][1]<800 and re.fullmatch(r'\s*\d+\s*',s['text'])])
    low=[x['rect'].y0 for x in page.get_drawings() if x['rect'].width>300 and x['rect'].y0>rifbot-3]+[s['bbox'][1] for s in sp if s['size']<11 and s['bbox'][1]>rifbot-1 and s['bbox'][1]<800]
    gap=min(low)-rifbot
    lays=[]
    for n in group:
        lab=str(n['num']); labw=D7.text_length(lab,fontsize=SZ); dhx=XR-labw-2.6
        toks=n['text'].split(); spw=RS.text_length(' ',fontsize=SZ)
        fr=dhx-sum(AR.ww(w,True) for w in n['dh'].split())-F7.text_length(' ',fontsize=SZ)*(len(n['dh'].split())-1)-D7.text_length('.',fontsize=SZ)-spw
        lines=[];cur=[];cw=0;avail=fr-XL
        for t in toks:
            w=AR.ww(t)
            if cur and cw+spw+w>avail: lines.append(cur);cur=[];cw=0;avail=XR-XL
            cw+=(spw if cur else 0)+w; cur.append(t)
        lines.append(cur); lays.append((lab,labw,dhx,spw,lines))
    ntot=sum(len(l[4]) for l in lays); yb=ys[-1]
    need=yb+ntot*LEAD+3.6-maxbot; U=0.0; dl=0.0
    if need>0:
        U=min(need,max(0.0,gap-mingap)); rest=need-U
        if rest>0: dl=rest/(L-1+ntot)
    assert dl<=dmax,('no room',need,U,dl)
    lead=LEAD-dl
    # insertion index (line index in ys) for each new note: before first label with number > num
    ins=[]
    for n in group:
        later=[y for y,k in labels if k>n['num']]
        if later:
            yl=min(later); idx=min(range(L),key=lambda i:abs(ys[i]-yl))
        else: idx=L
        ins.append(idx)
    # new y for each existing line
    def before(i): return sum(len(lays[k][4]) for k in range(len(group)) if ins[k]<=i)
    newy=[ys[i]-U-i*dl+before(i)*lead for i in range(L)]
    W,H=page.rect.width,page.rect.height
    src=fitz.open(); src.insert_pdf(doc,from_page=pno,to_page=pno)
    doc.delete_page(pno); page=doc.new_page(pno,width=W,height=H)
    Yt=rifbot+1.0; bands=[(0,Yt,0.0),(Yt,ys[0]-9.9,-U),(ys[0]-9.9,ys[0]+3.4,newy[0]-ys[0])]
    for i in range(1,L):
        split=max(ys[i-1]+3.4,ys[i]-9.9)
        if split>ys[i-1]+3.4: bands.append((ys[i-1]+3.4,split,-U-i*dl+before(i-1)*lead))
        bands.append((split,ys[i]+3.4,newy[i]-ys[i]))
    bands.append((ys[-1]+3.4,800,newy[-1]-ys[-1])); bands.append((800,H,0.0))
    # marker operations in the Rif (computed first, so the moved pieces can be left out of the fixed band)
    ops=[]
    for n in sorted(group,key=lambda n:n['wx']):
        lab=str(n['num']); mw=D4.text_length(lab,fontsize=7.5); base=n['base']; wx=n['wx']; col=n['col']
        def incol(s): return (s['bbox'][0]>283) if col==0 else (s['bbox'][2]<264)
        linesp=[s for s in sp if s['text'].strip() and incol(s) and s['bbox'][0]<wx-0.5 and s['bbox'][1]<rifbot and base-11<(s['bbox'][1]+s['bbox'][3])/2<base+3 and s['size']<16]
        lineleft=min([s['bbox'][0] for s in linesp] or [wx])
        colL=46.0 if col==1 else 293.5
        slack=lineleft-(colL-8.0); sx=1.0; Rr=None; dx=0.0
        if lineleft<wx-0.6:
            if slack<mw: sx=max(0.5,slack/mw) if slack>2 else 0.5
            dx=mw*sx; Rr=fitz.Rect(lineleft-1.0,base-13.6,wx-0.05,base+5.4)
        ops.append(dict(lab=lab,mw=mw,base=base,wx=wx,sx=sx,Rr=Rr,dx=dx,slack=slack))
    regs=sorted([o['Rr'] for o in ops if o['Rr'] is not None],key=lambda r:r.y0)
    overlap=any(regs[i].y1>regs[i+1].y0 for i in range(len(regs)-1))
    def show(a,b,dy,x0=0,x1=None):
        x1=W if x1 is None else x1
        if b>a+0.05 and x1>x0+0.05: page.show_pdf_page(fitz.Rect(x0,a+dy,x1,b+dy),src,0,clip=fitz.Rect(x0,a,x1,b))
    for a,b,dy in bands:
        if a==0 and regs and not overlap:
            y=0.0
            for r in regs:
                show(y,r.y0,0); show(r.y0,r.y1,0,0,r.x0); show(r.y0,r.y1,0,r.x1,W); y=r.y1
            show(y,b,0)
        else: show(a,b,dy)
    rep=[]
    for o in ops:
        if o['Rr'] is not None:
            Rr=o['Rr']
            if overlap: page.draw_rect(Rr,color=None,fill=(1,1,1))
            page.show_pdf_page(fitz.Rect(Rr.x0-o['dx'],Rr.y0,Rr.x1-o['dx'],Rr.y1),src,0,clip=Rr)
        draw_num(page,o['lab'],o['wx'],o['base']-3.7,D4,7.5,o['mw']*o['sx'] if o['sx']<1 else None)
        rep.append((o['lab'],round(o['sx'],2),round(o['slack'],1)))
    tw=fitz.TextWriter(page.rect)
    for k,(n,(lab,labw,dhx,spw,lines)) in enumerate(zip(group,lays)):
        idx=ins[k]; prevnew=sum(len(lays[j][4]) for j in range(k) if ins[j]<=idx)
        if idx<L: y=ys[idx]-U-idx*dl+prevnew*lead
        else: y=newy[-1]+lead+(prevnew - before(L-1))*lead if L else 0
        tw.append((XR-labw,y),lab,font=D7,fontsize=SZ)
        x=dhx
        def put(word,dhf):
            nonlocal x
            for f,t in AR.runs(word,dhf):
                vis=''.join(AR.SWAP.get(c,c) for c in reversed(t)); wd=f.text_length(t,fontsize=SZ); x-=wd; tw.append((x,y),vis,font=f,fontsize=SZ)
        for j,w in enumerate(n['dh'].split()):
            if j: x-=F7.text_length(' ',fontsize=SZ)
            put(w,True)
        dw=D7.text_length('.',fontsize=SZ); x-=dw; tw.append((x,y),'.',font=D7,fontsize=SZ); x-=spw
        for li,ln in enumerate(lines):
            if li>0: y+=lead; x=XR
            gapw=spw
            if li<len(lines)-1 and len(ln)>1:
                tot=sum(AR.ww(t) for t in ln); gapw=((x-XL)-tot)/(len(ln)-1)
            for t in ln: put(t,False); x-=gapw
    tw.write_text(page,color=(0,0,0))
    return dict(page=pno+1,nums=[n['num'] for n in group],U=round(U,1),dl=round(dl,2),marks=rep)
