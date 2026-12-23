# undo.py tab dlkey nextkey : tab reported NOTREADY -> restore
import json,sys
tab,dl,nx=sys.argv[1:]
inf=json.load(open('inflight.json'));inf[tab]=dl;json.dump(inf,open('inflight.json','w'))
p=json.load(open('pending.json'));p.insert(0,nx);json.dump(p,open('pending.json','w'))
