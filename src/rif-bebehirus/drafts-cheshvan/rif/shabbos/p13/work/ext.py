import csv,collections,sys,statistics
def lines(n,d='/home/claude/rif/shabbos/p13/work/ocr'):
    rows=[r for r in csv.DictReader(open(f'{d}/t{n}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE) if r['level']=='5' and (r['text'] or '').strip()]
    L=collections.OrderedDict()
    for r in rows:
        L.setdefault((r['block_num'],r['par_num'],r['line_num']),[]).append(r)
    out=[]
    for k,ws in L.items():
        hs=sorted(int(w['height']) for w in ws); med=hs[len(hs)//2]
        conf=statistics.mean(float(w['conf']) for w in ws)
        x0=min(int(w['left']) for w in ws); x1=max(int(w['left'])+int(w['width']) for w in ws)
        y0=min(int(w['top']) for w in ws); y1=max(int(w['top'])+int(w['height']) for w in ws)
        out.append(dict(page=n,h=med,conf=conf,x0=x0,x1=x1,y0=y0,y1=y1,words=[w['text'] for w in ws]))
    return out
if __name__=='__main__':
    for l in lines(int(sys.argv[1])):
        print(l['h'],round(l['conf']),l['x0'],l['x1'],l['y0'],' '.join(l['words'])[:70])
