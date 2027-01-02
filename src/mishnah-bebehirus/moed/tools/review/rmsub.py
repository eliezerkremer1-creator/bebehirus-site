import importlib,sys,json,io,subprocess
sys.path.insert(0,'.')
sl=sys.argv[1]; m=importlib.import_module('data_'+sl); acts=[]
for p,ms,sub in json.loads(sys.argv[2]):
    c=[i for i,(a,g) in enumerate(m.GUF[p][ms]) if sub in g]
    if len(c)!=1: print('?',p,ms,sub,c); continue
    acts.append([p,ms,c[0],None])
json.dump(acts,open('/tmp/a_'+sl+'.json','w'))
print(subprocess.run(['python3','/home/claude/mishnah-rav/moed/tools/review/apply.py',sl,'/tmp/a_'+sl+'.json'],capture_output=True,text=True).stdout)
