# בודק ששני הטורים בהקדמות נגמרים באותו קו
import fitz,sys
d=fitz.open(sys.argv[1])
for n in range(5,37):
    p=d[n]; W=p.rect.width; H=p.rect.height; r=[];l=[]
    for b in p.get_text('dict')['blocks']:
        for x in b.get('lines',[]):
            for s in x['spans']:
                if not s['text'].strip(): continue
                x0,y0,x1,y1=s['bbox']; y=s['origin'][1]
                if y<70 or y>H-45: continue
                if x0>W/2: r.append(y)
                elif x1<W/2: l.append(y)
    if r and l: 
        t=(round(max(r)-max(l),1),round(min(r)-min(l),1)); print(n+1,t,'' if abs(t[0])<1 else '<<<')
