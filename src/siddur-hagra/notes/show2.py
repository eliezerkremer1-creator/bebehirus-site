import json,sys
S=json.load(open('notes/sub.json')); MR={int(k):v.strip() for k,v in json.load(open('notes/mr.json')).items()}
a,b=float(sys.argv[1]),float(sys.argv[2])
for o in S:
    n=int(o['id'].split('.')[0])
    if not a<=n<=b or o['ov']>=.8: continue
    print(o['id']+'|'+o['txt'])
    if o['ov']>=.6: print('   ~MR%d: %s'%(o['mr'],MR[o['mr']][:300]))
