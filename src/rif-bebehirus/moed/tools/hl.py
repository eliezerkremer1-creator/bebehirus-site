import fitz,re,sys
sys.path.insert(0,'/home/claude/er')
import hscan,hchk,renum as R, addhag as A
L22=hchk.L22; D7,F7=A.D7,A.F7
def mark_width(t,size): return 2*D7.text_length('(',fontsize=size)+F7.text_length(t,fontsize=size)
def draw_mark(page,t,right,y,size,maxw=None):
    w=mark_width(t,size); pw=D7.text_length('(',fontsize=size); tw=fitz.TextWriter(page.rect); x=right-w
    tw.append((x,y),'(',font=D7,fontsize=size); tw.append((x+pw,y),t[::-1],font=F7,fontsize=size); tw.append((right-pw,y),')',font=D7,fontsize=size)
    if maxw is not None and w>maxw+0.01: tw.write_text(page,color=(0,0,0),morph=(fitz.Point(right,y),fitz.Matrix(maxw/w,1)))
    else: tw.write_text(page,color=(0,0,0))
def plan(doc,stars,pm0=None):
    """stars: list of dict(pno,key,id). returns info and sets star['letter']; shift fn"""
    info,pm,probs,bad,_=hchk.check(doc,pm0); assert not probs and not bad,(probs,bad)
    allm=[(pg['pno'],m) for pg in info for m in pg['markers']]
    for s in stars:
        prk=pm[s['pno']]; before=[m['ord'] for pno,m in allm if m['prk']==prk and (pno<s['pno'] or (pno==s['pno'] and m['key']<s['key']))]
        s['prk']=prk; s['pred']=max(before) if before else -1
    stars.sort(key=lambda s:(s['prk'],s['pred'],s['pno'],s['key']))
    cnt={}
    for s in stars:
        c=cnt.get(s['prk'],0); s['ord']=s['pred']+1+c; cnt[s['prk']]=c+1; s['letter']=L22[s['ord']%22]
    def shift(prk,o): return sum(1 for s in stars if s['prk']==prk and s['pred']<o)
    return info,pm,shift
def reletter(doc,info,pm,shift):
    n=0; rep=[]
    for i,pg in enumerate(info):
        todo=[]
        for m in pg['markers']:
            sh=shift(m['prk'],m['ord'])
            if sh: todo.append(('m',m,L22[(m['ord']+sh)%22]))
        for l in pg['labels']:
            # find its marker: same page, else previous pages
            mm=None; j=i
            while mm is None and j>=max(0,i-4):
                c=[m for m in info[j]['markers'] if m['t']==l['t']]
                if c: mm=c[-1] if j<i else c[0]
                j-=1
            if mm is None: rep.append(('label without marker',pg['pno']+1,l['t'])); continue
            sh=shift(mm['prk'],mm['ord'])
            if sh: todo.append(('l',l,L22[(mm['ord']+sh)%22]))
        if not todo: continue
        page=doc[pg['pno']]
        for kind,o,new in todo:
            bb=o['bbox']; y=o['org'][1]; mid=2.6 if kind=='m' else 3.2
            page.add_redact_annot(fitz.Rect(bb[0]+0.3,y-mid-1.0,bb[2]-0.3,y-mid+1.0),fill=None)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        for kind,o,new in todo:
            bb=o['bbox']; y=o['org'][1]; size=8.0 if kind=='m' else 9.6
            oldw=bb[2]-bb[0]; neww=mark_width(new,size); dx=neww-oldw; n+=1
            sl=[s for b in page.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
            if kind=='m':
                base=y+4.0; col0=bb[0]>283
                row=[s for s in sl if s['text'].strip() and s['size']<16 and s['bbox'][2]<=bb[0]+0.6 and s['bbox'][1]<pg['rifbot'] and base-11<(s['bbox'][1]+s['bbox'][3])/2<base+3 and (s['bbox'][0]>283)==col0]
                gap=bb[0]-max(s['bbox'][2] for s in row) if row else 99
                if dx>max(gap-0.8,0)+0.05 and row:
                    need=dx-max(gap-0.8,0); lim=(293.5 if col0 else 46.0)-8.0; ll=min(s['bbox'][0] for s in row); sh=min(need,max(0.0,ll-lim))
                    if sh>0.05:
                        src=fitz.open(); src.insert_pdf(doc,from_page=pg['pno'],to_page=pg['pno'])
                        Rr=fitz.Rect(ll-1.0,base-13.6,bb[0]-0.15,base+5.4)
                        page.add_redact_annot(fitz.Rect(Rr.x0,base-6,Rr.x1,base-1),fill=None); page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
                        page.draw_rect(Rr,color=None,fill=(1,1,1)); page.show_pdf_page(fitz.Rect(Rr.x0-sh,Rr.y0,Rr.x1-sh,Rr.y1),src,0,clip=Rr)
                    avail=oldw+max(gap-0.8,0)+sh
                    if neww>avail+0.3: rep.append(('squeezed',pg['pno']+1,new,round(avail/neww,2))); draw_mark(page,new,bb[2],y,size,avail)
                    else: draw_mark(page,new,bb[2],y,size)
                else: draw_mark(page,new,bb[2],y,size)
            else:
                right=532.6
                if abs(dx)>0.3:
                    row=[s for s in sl if s['text'].strip() and s['size']<11 and s['bbox'][2]<=bb[0]+0.6 and y-8<(s['bbox'][1]+s['bbox'][3])/2<y+2]
                    if row:
                        ll=min(s['bbox'][0] for s in row)
                        src=fitz.open(); src.insert_pdf(doc,from_page=pg['pno'],to_page=pg['pno'])
                        Rr=fitz.Rect(ll-0.8,y-9.9,bb[0]-0.1,y+3.1)
                        page.add_redact_annot(fitz.Rect(Rr.x0,y-4.5,Rr.x1,y-1.5),fill=None); page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
                        page.draw_rect(Rr,color=None,fill=(1,1,1))
                        tgt=fitz.Rect(max(Rr.x0-dx,61.9) if dx>0 else Rr.x0,Rr.y0,Rr.x1-dx,Rr.y1)
                        page.show_pdf_page(tgt,src,0,clip=Rr,keep_proportion=False)
                draw_mark(page,new,right,y,size)
    return n,rep
