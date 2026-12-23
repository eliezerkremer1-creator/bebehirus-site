import fitz,re,sys,itertools
HEB=re.compile(r'^[א-ת]{1,3}$')
def scan(doc):
    out=[]
    for p in doc:
        sl=[s for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
        big=[s['bbox'][3] for s in sl if s['size']>13 and 66<s['bbox'][1]<790]
        info=dict(pno=p.number,markers=[],labels=[],stars_m=[],stars_l=[],rifbot=max(big) if big else None)
        if big:
            rb=info['rifbot']
            par8=[s for s in sl if s['text'].strip() in('(',')',')(','()') and abs(s['size']-8.0)<0.06]
            par96=[s for s in sl if s['text'].strip() in('(',')',')(','()') and abs(s['size']-9.6)<0.06]
            for s in sl:
                t=s['text'].strip(); bb=s['bbox']
                if t=='(*)':
                    (info['stars_m'] if abs(s['size']-8.0)<0.06 else info['stars_l']).append(dict(bbox=bb,org=s['origin'],key=(0 if (bb[0]+bb[2])/2>275 else 1,round(s['origin'][1]+4,0),-(bb[0]+bb[2])/2)))
                    continue
                if not HEB.match(t) or 'Bold' not in s['font'] and 'bold' not in s['font'].lower(): continue
                if abs(s['size']-8.0)<0.06 and bb[3]<rb+2:
                    pr=[q for q in par8 if abs(q['origin'][1]-s['origin'][1])<1 and (abs(q['bbox'][0]-bb[2])<1.2 or abs(q['bbox'][2]-bb[0])<1.2 or (q['bbox'][0]<bb[0] and q['bbox'][2]>bb[2]))]
                    if len(pr)>=2 or (pr and len(pr[0]['text'].strip())==2):
                        x0=min(q['bbox'][0] for q in pr); x1=max(q['bbox'][2] for q in pr)
                        info['markers'].append(dict(t=t,bbox=(x0,bb[1],x1,bb[3]),org=s['origin'],lb=bb,key=(0 if (x0+x1)/2>275 else 1,round(s['origin'][1]+4,0),-(x0+x1)/2)))
                elif abs(s['size']-9.6)<0.06 and bb[1]>rb-2 and bb[2]>505:
                    pr=[q for q in par96 if abs(q['origin'][1]-s['origin'][1])<1 and (abs(q['bbox'][0]-bb[2])<1.2 or abs(q['bbox'][2]-bb[0])<1.2 or (q['bbox'][0]<bb[0] and q['bbox'][2]>bb[2]))]
                    if pr and max(q['bbox'][2] for q in pr)>530:
                        x0=min(q['bbox'][0] for q in pr)
                        info['labels'].append(dict(t=t,bbox=(x0,bb[1],532.6,bb[3]),org=s['origin'],lb=bb))
            for k in ('markers','labels'):
                seen=set(); u=[]
                for m in info[k]:
                    kk=(m['t'],round(m['bbox'][0]),round(m['bbox'][1]))
                    if kk not in seen: seen.add(kk); u.append(m)
                info[k]=u
            info['markers'].sort(key=lambda m:m['key']); info['labels'].sort(key=lambda m:m['org'][1])
        out.append(info)
    return out
if __name__=='__main__':
    d=fitz.open(sys.argv[1]); info=scan(d)
    seq=[m['t'] for pg in info for m in pg['markers']]
    print(len(seq),'markers',sum(len(pg['labels']) for pg in info),'labels', 'stars',sum(len(pg['stars_m']) for pg in info),sum(len(pg['stars_l']) for pg in info))
    print(' '.join(seq))
