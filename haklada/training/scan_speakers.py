import json,subprocess,time
d=json.load(open('heb.json')); sp=[x for v in d['speakers'].values() for x in v]
sp={x['id']:x for x in sp if not x.get('female') and not x.get('no_download') and (x.get('lecture_count') or 0)>=5}
sp=sorted(sp.values(),key=lambda x:-x['lecture_count'])
out=open('heb_scan.jsonl','w')
for x in sp:
    r=subprocess.run(['curl','-s','-m','30','-H','Platform: web','https://api.torahanytime.com/speakers/%d/lectures?limit=40&offset=0&language=5'%x['id']],capture_output=True,text=True).stdout
    try: l=[y for y in json.loads(r)['lecture'] if y.get('language')==5 and not y.get('no_download') and not y.get('ladies')]
    except Exception: l=[]
    if l: out.write(json.dumps({'id':x['id'],'name':(x['name_first'] or '')+' '+x['name_last'],'count':x['lecture_count'],'org':x.get('org'),'heb':[{k:y.get(k) for k in ('id','title','duration','date_recorded','language')} for y in l]},ensure_ascii=False)+'\n'); out.flush()
    time.sleep(.4)
print('done',len(sp))
