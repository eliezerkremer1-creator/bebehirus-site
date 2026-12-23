import json,sys,subprocess
dl=sys.argv[1]
p=json.load(open('pending.json'));nx=p.pop(0) if p else '-'
json.dump(p,open('pending.json','w'))
open('lastpop.txt','a').write(f'{dl} {nx}\n')
print(subprocess.run(['python3','step.py',dl,nx],capture_output=True,text=True).stdout)
