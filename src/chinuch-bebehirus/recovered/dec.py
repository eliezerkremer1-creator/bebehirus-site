import pymupdf,re,sys,unicodedata
from fontTools.ttLib import TTFont
def gmap(path):
    f=TTFont(path); go=f.getGlyphOrder(); rc={}
    for cp,n in f.getBestCmap().items(): rc.setdefault(n,chr(cp))
    m={}
    for i,n in enumerate(go):
        if n in rc: m[i]=rc[n]; continue
        b=n.split('.')[0]; s=''
        if b.startswith('uni') and len(b)>=7:
            try: s=''.join(chr(int(b[k:k+4],16)) for k in range(3,len(b),4))
            except: s=''
        elif '_' in b:
            s=''.join(rc.get(x,'') for x in b.split('_'))
        if s: m[i]=s
    return m,go
MIR=str.maketrans('()[]',')(][')
FR,FRGO=gmap('/home/claude/fonts/FrankRuhlLibre[wght].ttf')
DV,DVGO=gmap('/home/claude/fonts/DavidLibre-Regular.ttf')
def nfd(s): return ''.join(unicodedata.normalize('NFD',x) if 0xfb1d<=ord(x)<=0xfb4f else x for x in s)
def short(f): return f.replace('Frank-Ruhl-Libre','FR').replace('David-Libre','DV').replace('StamTaamim-Medium','ST')
def page_glyphs(p):
    G=[]
    for si,s in enumerate(p.get_texttrace()):
        fn=short(s['font']); m=FR if fn.startswith('FR') else DV if fn.startswith('DV') else None
        ch=s['chars']; i=0
        while i<len(ch):
            u,g,(x,y),bb=ch[i]; t=chr(u); j=i+1
            while j<len(ch) and ch[j][1]==-1: t+=chr(ch[j][0]); j+=1
            if m is not None and g in m: t=m[g].translate(MIR)
            elif m is not None: t='\ufffd'
            G.append((x,y,fn,round(s['size'],1),nfd(t),g,bb,si)); i=j
    return G
def page_lines(p,ytol=3.0):
    G=page_glyphs(p); L=[]
    for g in G:
        col=0 if g[0]>297.6 else 1
        for l in L:
            if l['col']==col and abs(l['y']-g[1])<ytol: l['g'].append(g); break
        else: L.append({'col':col,'y':g[1],'g':[g]})
    L.sort(key=lambda l:(l['col'],l['y']))
    return L
def runs(l):
    """logical-order runs [(font,size,text,x_right,x_left)]"""
    sp={}
    for g in l['g']: sp.setdefault(g[7],[]).append(g)
    gs=[g for k in sorted(sp,key=lambda k:-max(q[6][2] for q in sp[k])) for g in reversed(sp[k])]; R=[]
    for x,y,fn,sz,t,g,bb,si in gs:
        if R and R[-1][0]==fn and R[-1][1]==sz: R[-1][2]+=t; R[-1][4]=min(R[-1][4],bb[0])
        else: R.append([fn,sz,t,bb[2],bb[0]])
    for r in R: r[2]=re.sub(r'[0-9A-Za-z@.\-]{2,}',lambda m:m.group(0)[::-1] if re.search('[0-9A-Za-z]',m.group(0)) else m.group(0),r[2])
    return R
if __name__=='__main__':
    d=pymupdf.open(sys.argv[1])
    for l in page_lines(d[int(sys.argv[2])]):
        xs=[g[6][0] for g in l['g']]+[g[6][2] for g in l['g']]
        print(l['col'],round(l['y']),round(min(xs)),round(max(xs)),'|',' ¦ '.join('%s%s:%s'%(r[0],r[1],r[2]) for r in runs(l)))
