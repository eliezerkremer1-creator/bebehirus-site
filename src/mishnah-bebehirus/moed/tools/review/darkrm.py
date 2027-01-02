import importlib,sys,io,json
sys.path.insert(0,'.')
sl=sys.argv[1]; m=importlib.import_module('data_'+sl)
fn='data_%s.py'%sl; s=io.open(fn,encoding='utf8').read()
for p,ms,sub in json.loads(sys.argv[2]):
    c=[d for d in m.DARK[p][ms] if sub in d]
    if len(c)!=1: print('?',p,ms,sub,len(c)); continue
    d=c[0]; ok=False
    for qt in ('"%s"'%d.replace('"','\\"'),"'%s'"%d):
        if s.count(qt)==1:
            for v in (qt+', ', ', '+qt, qt):
                if v in s: s=s.replace(v,'',1); ok=True; break
            break
    print('rm' if ok else 'FAIL',p,ms,d[:50])
import re as _r
s=_r.sub(r'\n\s+,\n','\n',s); s=s.replace('[, ','[').replace(', ]',']')
io.open(fn,'w',encoding='utf8').write(s)
