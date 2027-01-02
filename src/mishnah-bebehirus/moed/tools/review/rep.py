import importlib,sys,re
sys.path.insert(0,'.')
def w(x): return re.findall(u'[א-ת]{3,}',x)
def st(x): return re.sub(u'^[ובלכמשה]{1,2}(?=[א-ת]{3})','',x)
tot=0
for sl in sys.argv[1:]:
    m=importlib.import_module('data_'+sl); n=0
    for p in sorted(m.GUF):
        for ms in sorted(m.GUF[p]):
            for i,(a,g) in enumerate(m.GUF[p][ms]):
                aw=set(st(x) for x in w(a)); gw=[st(x) for x in w(g)]
                c=[x for x in gw if x in aw]
                if len(set(c))>=2 and len(g)<60:
                    n+=1
                    if '-v' in sys.argv: pass
                    print("%s %d:%d#%d [%s] – %s"%(sl,p,ms,i,a,g))
    tot+=n
print(tot,file=sys.stderr)
