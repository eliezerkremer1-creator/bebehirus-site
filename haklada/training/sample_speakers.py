import json,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
ids=[1143,1033,589,882,860,1148,121,897,604,1504,1464,1526,1120,624,693,1411,1244,1234,1119,1451,1153,1160,974,1284]
sp={}
for l in open('heb_scan.jsonl'):
    x=json.loads(l); sp[x['id']]=x
os.makedirs('samples',exist_ok=True)
H=['-H','Platform: web']
def one(i):
    x=sp[i]; c=[y for y in x['heb'] if (y['duration'] or 0)>240 and re.search('[א-ת]',y['title'] or '')] or [y for y in x['heb'] if (y['duration'] or 0)>240]
    if not c: return i,x['name'],'none'
    y=c[len(c)//2]
    try: L=json.loads(subprocess.run(['curl','-s','-m','30',*H,'https://api.torahanytime.com/lectures/%d/download'%y['id']],capture_output=True,text=True).stdout)['link']
    except Exception as e: return i,x['name'],'nolink'
    h=subprocess.run(['curl','-sL','-m','30','-r','0-1','-D','-','-o','/dev/null',L],capture_output=True,text=True).stdout
    m=re.search(r'content-range: bytes 0-1/(\d+)',h,re.I)
    if not m: return i,x['name'],'norange'
    tot=int(m[1]); bps=tot/y['duration']; a=int(tot*.35); b=int(a+75*bps)
    f='samples/%d.mp3'%i
    subprocess.run(['curl','-sL','-m','90','-r','%d-%d'%(a,b),'-o',f,L])
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','5','-i',f,'-t','60','-ar','16000','-ac','1','samples/%d.wav'%i])
    return i,x['name'],y['id'],y['title'],75
with ThreadPoolExecutor(3) as ex: r=list(ex.map(one,ids))
json.dump(r,open('samples/index.json','w'),ensure_ascii=False)
for q in r: print(q)
json.dump({'minutes':{'test-501799':10,**{'sample-%s'%q[2]:1.25 for q in r if len(q)==5}}},open('ledger.json','w'))
