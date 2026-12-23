import fitz,sys
sys.path.insert(0,'/home/claude/er'); import hscan, renum as R
L22='אבגדהוזחטיכלמנסעפצקרשת'
def pagemap(doc):
    info=R.scan(doc); pp,_=R.perakim(info); m={}; cur=None
    for i in range(len(doc)):
        if i in pp: cur=pp[i]
        m[i]=cur
    # a page before the first marker page of a perek belongs to the next perek if it has no rashi markers: refine using rif presence
    return m
def check(doc,pm=None):
    info=hscan.scan(doc); pm=pm or pagemap(doc); probs=[]; ordn={}; prk=None; o=-1
    for pg in info:
        p=pm[pg['pno']]
        for m in pg['markers']:
            if p!=prk and m['t']=='א' and o%22!=21 or prk is None: prk=p; o=-1
            if p!=prk: prk=p; o=-1
            o+=1; m['ord']=o; m['prk']=p
            if L22[o%22]!=m['t']: probs.append((pg['pno']+1,m['t'],L22[o%22])); o=L22.index(m['t'])+22*(o//22)
    bad=[]
    for i,pg in enumerate(info):
        ms=[m['t'] for m in pg['markers']]; prev=[m['t'] for m in info[i-1]['markers']] if i else []
        ex=[l['t'] for l in pg['labels'] if l['t'] not in ms and l['t'] not in prev]; mi=[t for t in ms if t not in [l['t'] for l in pg['labels']]]
        if ex or mi: bad.append((pg['pno']+1,ex,mi))
    stars=sum(len(pg['stars_m'])+len(pg['stars_l']) for pg in info)
    return info,pm,probs,bad,stars
if __name__=='__main__':
    for f in sys.argv[1:]:
        info,pm,probs,bad,stars=check(fitz.open(f)); print(f[-30:],'markers',sum(len(p['markers']) for p in info),'PROBS',probs[:12],'BAD',bad[:8],'stars',stars)
