import importlib,sys,io,re,json
sys.path.insert(0,'.')
sl=sys.argv[1]; acts=json.load(io.open(sys.argv[2],encoding='utf8'))
m=importlib.import_module('data_'+sl)
fn='data_%s.py'%sl; s=io.open(fn,encoding='utf8').read()
def q(x): return x.replace('\\','\\\\').replace('"','\\"')
def words(x): return set(re.findall(u'[א-ת]{2,}',x))
log=[]
for p,ms,i,new in acts:
    a,g=m.GUF[p][ms][i]
    t='("%s", "%s")'%(q(a),q(g))
    c=s.count(t)
    if c!=1:
        t2="('%s', '%s')"%(a,g)
        if s.count(t2)==1: t=t2;c=1
    if c!=1: print('SKIP tuple',p,ms,i,c,a); continue
    if new is not None:
        s=s.replace(t,'("%s", "%s")'%(q(a),q(new))); log.append((p,ms,a,g,new)); continue
    for v in (t+', ', ', '+t, t):
        if v in s: s=s.replace(v,'',1); break
    log.append((p,ms,a,g,None))
    gw=words(g); best=None;bs=0
    for d in m.DARK.get(p,{}).get(ms,[]):
        dw=words(d)
        if not dw: continue
        sc=min(len(gw&dw)/max(1,len(gw)),len(gw&dw)/len(dw))
        if sc>bs: bs=sc;best=d
    if best and bs>=0.6:
        for qt in ('"%s"'%q(best),"'%s'"%best):
            if s.count(qt)==1:
                for v in (qt+', ', ', '+qt, qt):
                    if v in s: s=s.replace(v,'',1); break
                break
        else: print('DARK not unique',p,ms,best[:40])
    else: print('DARK no match',p,ms,g[:40],'|',(best or '')[:40],round(bs,2))
import re as _r
s=_r.sub(r'\n\s+,\n','\n',s); s=s.replace('[, ','[').replace(', ]',']')
io.open(fn,'w',encoding='utf8').write(s)
json.dump(log,io.open('/home/claude/mishnah-rav/moed/review/log_%s.json'%sl,'a',encoding='utf8'),ensure_ascii=False); 
print(len(log),'done')
