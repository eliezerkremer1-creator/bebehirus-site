# Usage: python3 -I chunks.py <work dir> <id>... ; joins the segments into pieces of up to 25 seconds, for correction
import json,os,sys
os.chdir(sys.argv[1]); os.makedirs('chunks',exist_ok=True)
for i in sys.argv[2:]:
    seg=json.load(open('tr/%s.json'%i)); out=[]
    for x in seg:
        if x['e']-x['s']>28: continue
        if out and x['e']-out[-1]['s']<=25 and x['s']-out[-1]['e']<2: out[-1]['e']=x['e']; out[-1]['heard']+=' '+x['t']
        else: out.append({'s':x['s'],'e':x['e'],'heard':x['t']})
    json.dump(out,open('chunks/%s.json'%i,'w'),ensure_ascii=False)
    print('##',i); [print(k,o['heard']) for k,o in enumerate(out) if o['e']-o['s']>2]
