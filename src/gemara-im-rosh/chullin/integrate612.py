import json,os
M_DIR='/home/claude/myt/'
D=json.load(open('/home/claude/build/kitzur_myt.json'))
D['M']=[m for m in D['M'] if m['perek']<=5]
def pick(*names):
    for n in names:
        if os.path.exists(M_DIR+n): return M_DIR+n
    return None
add=[]
plan=[(6,range(383,389),'6'),(7,range(388,418),'7'),(8,range(416,452),'8'),(None,range(450,458),'L')]
for P,pages,tag in plan:
    for pg in pages:
        f=pick(f'outfix_{tag}_{pg}.json',f'out{tag}_{pg}.json')
        if not f: continue
        for x in json.load(open(f))['notes']:
            if x.get('heading'): continue
            per=x.get('perek') or P
            if x.get('cont'):
                if not add: continue
                p=add[-1]; t=x.get('t','').strip(); dh=x.get('dh','').strip()
                if dh: p['dh']=(p['dh']+' '+dh).strip()
                p['t']=(p['t']+' '+t).strip(); continue
            add.append({'perek':per,'l':x.get('l','').strip(),'dh':x.get('dh','').strip(),'t':x.get('t','').strip(),'pg':pg})
D['M']+=add
from collections import Counter
print('MYT added',len(add),Counter(a['perek'] for a in add))
qq=[a for a in add if '⟨?⟩' in a['dh']+a['t']]; print('with ⟨?⟩',len(qq))
for kf in ['/home/claude/kz/kitzur_p6.json','/home/claude/kz/kitzur_p7_fixed.json','/home/claude/kz/kitzur_p8_12.json']:
    D['K'].update(json.load(open(kf))['K'])
print('K',len(D['K']))
json.dump(D,open('/home/claude/build/kitzur_myt.json','w'),ensure_ascii=False)
