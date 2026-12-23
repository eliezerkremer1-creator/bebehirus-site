import pymupdf as f, json
B=6.83; W0,H0=438.85,608.93; W,H=425.2,595.28
src=f.open('src/old.pdf')
PAGES=list(range(35,47))+[49,50,51,63,64,65]+list(range(69,75))
for pn in PAGES:
    p=src[pn-1]
    r=f.Rect(58,536,92,557) if pn%2 else f.Rect(346,536,382,557)
    p.add_redact_annot(r, fill=None)
    p.apply_redactions(images=f.PDF_REDACT_IMAGE_NONE, graphics=f.PDF_REDACT_LINE_ART_NONE)
TXT={1:(112,392),0:(48,330)}      # text block x by parity (1=odd)
COL={1:(108,W0),0:(0,331)}
DX={(0,1):63,(1,0):-63}
def lines(pn):
    p=src[pn-1]; par=pn%2; L=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            x0,y0,x1,y1=l['bbox']
            if x1<TXT[par][0]-5 or x0>TXT[par][1]+5: continue
            L.append((y0,y1))
    L.sort(); M=[]
    for a,b in L:
        if M and a<M[-1][1]-1: M[-1]=(M[-1][0],max(M[-1][1],b))
        else: M.append((a,b))
    return M
LN={pn:lines(pn) for pn in PAGES}
import numpy as np
CUTS={}
def blankrows(pn):
    if pn in CUTS: return CUTS[pn]
    par=pn%2; x0,x1=TXT[par]; z=4
    pix=src[pn-1].get_pixmap(matrix=f.Matrix(z,z), clip=f.Rect(x0,0,x1,H0), colorspace=f.csGRAY)
    a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
    blank=(a.min(axis=1)>200)
    res=[]; i=0
    while i<len(blank):
        if blank[i]:
            j=i
            while j<len(blank) and blank[j]: j+=1
            if j-i>=3: res.append(((i+j)/2)/z)
            i=j
        else: i+=1
    CUTS[pn]=res; return res
def cuts(pn,a,b):
    return [c for c in blankrows(pn) if a<c<b]
TOP,BOT=50,563
def pack(name, segs, first_par):
    out_ids=[]; q=[list(s) for s in segs]; par=first_par; k=0
    while q:
        doc=f.open(); pg=doc.new_page(width=W,height=H)
        basepn=[s[0] for s in segs if s[0]%2==par]
        base=basepn[0] if basepn else (segs[0][0]+ (1 if segs[0][0]%2!=par else 0))
        pg.show_pdf_page(pg.rect, src, base-1, clip=f.Rect(B,B,W0-B,H0-B))
        c0,c1=COL[par]; pg.draw_rect(f.Rect(c0-B,0,c1-B,H),color=None,fill=(1,1,1))
        y=TOP
        while q:
            pn,a,b,gap=q[0]; room=BOT-y
            if b-a<=room: take=b
            else:
                cs=[c for c in cuts(pn,a,b) if c-a<=room]
                if not cs: break
                take=max(cs)
            sp=pn%2; dx=DX.get((sp,par),0); x0,x1=TXT[sp]; x0-=4; x1+=4
            pg.show_pdf_page(f.Rect(x0+dx-B,y-B,x1+dx-B,y+(take-a)-B), src, pn-1, clip=f.Rect(x0,a,x1,take))
            y+=take-a
            if take>=b: q.pop(0); y+=gap
            else: q[0][1]=take
        nm=f'{name}{k}'; doc.save(f'orn/old/{nm}.pdf'); out_ids.append(nm); k+=1; par^=1
    return out_ids
def ink(pn,a,b):
    par=pn%2; x0,x1=TXT[par]; z=4
    pix=src[pn-1].get_pixmap(matrix=f.Matrix(z,z), clip=f.Rect(x0,a,x1,b), colorspace=f.csGRAY)
    arr=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
    rows=np.where(arr.min(axis=1)<=200)[0]
    return (a+rows[0]/z-0.5, a+(rows[-1]+1)/z+0.5)
def S(pn,a,b,gap=3):
    t0,t1=ink(pn,a,b); return (pn,t0,t1,gap)
res={}
res['geula']=pack('G',[(49,442,522.75,-3),(49,522.75,542.75,-3),(49,542.75,556,0),(50,57.8,560,0),(51,52,560,0)],1)
res['maariv']=pack('M',[S(p,48,563) for p in range(35,43)]+[S(43,48,130,9),S(43,502,563)]+[S(p,48,563) for p in (44,45,46)],1)
res['birkat']=pack('B',[(69,50,562,0),(70,48,184,10),(70,492,562,0),(71,50,266,0),(72,50,561,0),(73,50,560,0),(74,52,522,0)],1)
json.dump(res,open('orn/old/packed.json','w')); print(res)
