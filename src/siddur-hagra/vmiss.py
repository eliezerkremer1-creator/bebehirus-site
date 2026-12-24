import json,re,sys
sys.path.insert(0,'.')
from verify_ae import nk,cs,cl,SEC,ALL
o=json.load(open('ae/verify.json'))
A=ALL['cl']
def runs(s):
    out=[]
    for seg in re.split('…|\\.\\.\\.|\\(|\\)|\\[|\\]|/|"|:',s):
        ws=seg.split(); cur=[]
        for w in ws:
            if re.search('[\u05B0-\u05BC]',w): cur.append(w)
            else:
                if len(cur)>=3: out.append(' '.join(cur))
                cur=[]
        if len(cur)>=3: out.append(' '.join(cur))
    return out
for kind in ('missing',):
    for l in o[kind]:
        p=[x.strip() for x in l.split('|')]
        rs=runs(p[-1])
        if not rs: print('?',p[1],'|',p[-1][:140]); continue
        bad=[r for r in rs if cl(r) not in A]
        if bad: print('MISSING',p[1],'|',len(bad),'/',len(rs),'|',bad[0][:70],'||',p[-1][:90])
