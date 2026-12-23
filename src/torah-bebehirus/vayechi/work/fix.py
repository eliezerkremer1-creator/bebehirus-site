import pymupdf as f, json, sys
d=f.open('orig.pdf'); blocks=json.load(open('blocks.json'))
T=[l.rstrip('\n').split('|',1) for l in open('onk.txt')]
arch=f.Archive('.')
css='@font-face{font-family:FR;src:url(FR.ttf)} div{font-family:FR;font-size:9.6pt;line-height:1.62;color:#333333;text-align:justify;direction:rtl}'
# notes top per page
def body_bottom(p):
    ys=[l['bbox'][1] for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) if 8.4<l['spans'][0]['size']<8.8 and l['bbox'][1]>300]
    return (min(ys)-18) if ys else 760
# redact
lines_by_block=[]
for i,(pid,txt) in enumerate(T):
    b=blocks[i];p=d[b['p']]
    for bl in p.get_text('dict')['blocks']:
        for l in bl.get('lines',[]):
            sz=l['spans'][0]['size'];x0,y0,x1,y1=l['bbox']
            if 9.4<sz<9.8 and x1<175 and b['y0']-1<=y0<=b['y1']+1:
                p.add_redact_annot(f.Rect(min(x0-3,50),y0-2,min(x1+3,168),y1+2),fill=False)
bb={}
for pn in set(b['p'] for b in blocks[:len(T)]):
    bb[pn]=body_bottom(d[pn]); d[pn].apply_redactions(images=0,graphics=0,text=0)
rep=[]
for i,(pid,txt) in enumerate(T):
    b=blocks[i];p=d[b['p']]
    nxt=blocks[i+1] if i+1<len(blocks) else None
    lim=(nxt['y0']-10) if nxt and nxt['p']==b['p'] else bb[b['p']]
    r=f.Rect(52,b['y0']-2.2,165.5,lim)
    sp,sc=p.insert_htmlbox(r,'<div>'+txt+'</div>',css=css,archive=arch,scale_low=1)
    if sp<0:
        r=f.Rect(52,b['y0']-2.2,165.5,lim+6)
        sp,sc=p.insert_htmlbox(r,'<div style="line-height:1.5">'+txt+'</div>',css=css,archive=arch,scale_low=1)
    used=r.height-sp if sp>=0 else None
    oldh=b['y1']-b['y0']
    rep.append((i,pid,b['p'],round(oldh),None if used is None else round(used),round(r.height)))
for x in rep:
    flag='' if x[4] is not None and x[4]<=x[3]+3 else ' <<'
    if flag or x[4] is None: print(x,flag)
d.save('new.pdf',garbage=3,deflate=True)
print('done')
