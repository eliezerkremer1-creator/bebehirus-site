import json,sys,subprocess
inf=json.load(open('inflight.json'))
for tab in sys.argv[1:]:
    dl=inf[tab]
    p=json.load(open('pending.json'));nx=p.pop(0) if p else '-'
    json.dump(p,open('pending.json','w'))
    import os
    nm=nx;i=2
    while os.path.exists(f'/mnt/user-data/uploads/Downloads/q_{nm}.png') or nm in inf.values():
        nm=f'{nx}_v{i}';i+=1
    inf[tab]=nm
    js=subprocess.run(['python3','step.py',dl,nx],capture_output=True,text=True).stdout
    open(f'js_{tab}.js','w').write(js)
    print('=== TAB',tab,'dl',dl,'next',nx);print(js)
json.dump(inf,open('inflight.json','w'))
