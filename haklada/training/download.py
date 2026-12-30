# Usage: python3 -I download.py <work dir> ; needs heb_scan.jsonl, samples/index.json, ledger.json there
import json,subprocess,os,re,sys,time
os.chdir(sys.argv[1]); os.makedirs('full',exist_ok=True)
GOAL={1148:90,897:90,121:90,882:80,604:90,1504:80,1244:80}   # minutes per speaker (10 hours)
CAP=19.5*60                                                  # permission is 20 hours in all
led=json.load(open('ledger.json')); M=led['minutes']
sampled={q[2] for q in json.load(open('samples/index.json')) if len(q)==5}  # kept aside for testing
sp={}
for l in open('heb_scan.jsonl'):
    x=json.loads(l); sp[x['id']]=x
man=[json.loads(l) for l in open('manifest.jsonl')] if os.path.exists('manifest.jsonl') else []
have={m['id'] for m in man}
for i,goal in GOAL.items():
    got=sum(m['minutes'] for m in man if m['speaker']==i)
    c=[y for y in sp[i]['heb'] if 180<=(y['duration'] or 0)<=3300 and re.search('[א-ת]',y['title'] or '')
       and not re.search('נשים|לנשים|בנות|סמינר|אידיש',y['title']) and y['id'] not in sampled|have]
    step=max(1,len(c)//12); c=[y for k in range(step) for y in c[k::step]]     # spread over different shiurim
    for y in c:
        mins=y['duration']/60
        if got>=goal: break
        if got+mins>goal+15 or sum(M.values())+mins>CAP: continue
        f='full/%d.mp3'%y['id']
        try: link=json.loads(subprocess.run(['curl','-s','-m','30','-H','Platform: web','https://api.torahanytime.com/lectures/%d/download'%y['id']],capture_output=True,text=True).stdout)['link']
        except Exception: print('no link',y['id'],flush=True); continue
        r=subprocess.run(['curl','-sfL','-m','600','--limit-rate','3M','-o',f,link])
        M['full-%d'%y['id']]=round(mins,2); json.dump(led,open('ledger.json','w'))
        if r.returncode: print('failed',y['id'],flush=True); continue
        m={'id':y['id'],'speaker':i,'name':sp[i]['name'],'title':y['title'],'minutes':round(mins,2)}
        man.append(m); open('manifest.jsonl','a').write(json.dumps(m,ensure_ascii=False)+'\n'); got+=mins
        print(m,flush=True); time.sleep(4)
print('TOTAL HOURS (all downloads): %.2f'%(sum(M.values())/60))
