import json,subprocess,os
inf=json.load(open('inflight.json'));dl=inf['154']
m=json.load(open('mik.json'));nx=m.pop(0) if m else '-'
json.dump(m,open('mik.json','w'))
nm=nx;i=2
while nx!='-' and (os.path.exists(f'/mnt/user-data/uploads/Downloads/q_{nm}.png') or nm in inf.values()):
    nm=f'{nx}_v{i}';i+=1
inf['154']=nm;json.dump(inf,open('inflight.json','w'))
js=subprocess.run(['python3','mstep.py',dl,nx],capture_output=True,text=True).stdout
open('js_154.js','w').write(js);print('=== TAB 154 dl',dl,'next',nx)
