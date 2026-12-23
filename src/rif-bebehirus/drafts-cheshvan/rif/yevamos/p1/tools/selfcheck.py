import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
txt=open(sys.argv[1],encoding='utf-8').read()
allr={}
def rtexts(m):
    if m not in allr:
        allr[m]=set(b for L in rashi_load(m).values() for a,b in L)
    return allr[m]
mas=[x[:-4] for x in os.listdir(S+'rashi_all')]
bad=0;n=0
for dh,t in re.findall(r'<<([^|<>]*)\|([^<>]*)>>',txt):
    n+=1
    ok=False
    for m in ['יבמות']+mas:
        if any(t in b for b in rtexts(m)): ok=True;break
    if not ok: bad+=1; print('RASHI NOT VERBATIM:',dh,t[:60])
print('rashi notes',n,'bad',bad)
srcs={}
def plain(p): 
    if p not in srcs: srcs[p]=strip(open(p,encoding='utf-8').read())
    return srcs[p]
files=[S+f for f in SAF.values()]+[S+'rmb_all/'+f for f in os.listdir(S+'rmb_all')]
for h in re.findall(r'^%([^|\n]*)\|',txt,flags=re.M):
    ok=any(h in plain(f) for f in files)
    print('HAGAHA',('OK' if ok else 'NOT FOUND'),h[:50])
