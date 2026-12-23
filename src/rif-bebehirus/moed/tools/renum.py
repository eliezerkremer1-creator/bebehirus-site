import fitz,re,sys,collections
def page_spans(p): return [(s,l) for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
def scan(doc,thr=275.0):
    """returns pages info: list of dict(markers=[...], labels=[...], rifbot)"""
    out=[]
    for p in doc:
        sl=page_spans(p)
        big=[s['bbox'][3] for s,l in sl if s['size']>13 and 66<s['bbox'][1]<790]
        info=dict(pno=p.number,markers=[],labels=[],rifbot=max(big) if big else None)
        if big:
            rb=info['rifbot']
            for s,l in sl:
                t=s['text'].strip()
                if not re.fullmatch(r'\d+',t): continue
                bb=s['bbox']
                if s['font'].startswith('DejaVu') and abs(s['size']-7.5)<0.1 and bb[3]<rb+2 and bb[1]>60:
                    xc=(bb[0]+bb[2])/2
                    info['markers'].append(dict(n=int(t),bbox=bb,org=s['origin'],bold='Bold' in s['font'],key=(0 if xc>thr else 1,round(s['origin'][1],0),-xc)))
                elif s['font'].startswith('DejaVu') and 'Bold' in s['font'] and abs(s['size']-9.5)<0.1 and bb[2]>529 and bb[1]>rb-2 and bb[3]<800:
                    info['labels'].append(dict(n=int(t),bbox=bb,org=s['origin']))
            for k in ('markers','labels'):
                seen=set(); u=[]
                for m in info[k]:
                    kk=(m['n'],round(m['bbox'][0]),round(m['bbox'][1]))
                    if kk not in seen: seen.add(kk); u.append(m)
                info[k]=u
            info['markers'].sort(key=lambda m:m['key']); info['labels'].sort(key=lambda m:m['org'][1])
        out.append(info)
    return out
def perakim(info):
    """assign perek index to each page having markers; returns list of (pno,perek) and problems"""
    prk=-1; last=0; probs=[]; pp={}
    for pg in info:
        for m in pg['markers']:
            if m['n']==1 and last!=0 or prk<0: prk+=1; last=0
            if m['n']!=last+1: probs.append((pg['pno']+1,last,m['n']))
            last=m['n']; m['prk']=prk
        if pg['markers']: pp[pg['pno']]=pg['markers'][0]['prk']
    return pp,probs
if __name__=='__main__':
    d=fitz.open(sys.argv[1]); info=scan(d); pp,probs=perakim(info)
    print(len(d),'pages; perakim',len(set(pp.values())),'markers',sum(len(p['markers']) for p in info),'labels',sum(len(p['labels']) for p in info),'problems',len(probs)); print(probs[:25])
    # label check
    bad=[]
    for i,pg in enumerate(info):
        ms={m['n'] for m in pg['markers']}; ls=[l['n'] for l in pg['labels']]
        firsts=set(ls)
        prev={m['n'] for m in info[i-1]['markers']} if i>0 else set()
        extra=[x for x in ls if x not in ms and x not in prev]
        miss=[x for x in ms if x not in firsts]
        if extra or miss: bad.append((pg['pno']+1,'extra',extra,'missing-on-page',miss))
    print('label mismatches',len(bad),bad[:15])
