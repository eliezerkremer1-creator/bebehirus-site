# builds gm/em_spots.json from "gemara_marks" (pages with the addendum) + manual spots for perek 1
import json,glob,re,os
sp=json.load(open('/home/claude/br/gm/em_spots_p1.json')) if os.path.exists('/home/claude/br/gm/em_spots_p1.json') else {}
for f in sorted(glob.glob('/home/claude/br/gm/em_*.json')):
    m=re.search(r'em_(\d+)\.json$',f)
    if not m: continue
    pg=int(m.group(1)); d=json.load(open(f)); L=[None]*len(d['entries']); any_=False
    for i,e in enumerate(d['entries']):
        gmk=e.get('gemara_marks')
        if isinstance(gmk,list) and gmk and all(isinstance(x,dict) and x.get('l') for x in gmk):
            L[i]=[{'l':x['l'],'before':x.get('before',''),'after':x.get('after','')} for x in gmk]; any_=True
    if any_ and str(pg) not in sp: sp[str(pg)]=L
json.dump(sp,open('/home/claude/br/gm/em_spots.json','w',encoding='utf-8'),ensure_ascii=False); print('pages with spots',len(sp))
