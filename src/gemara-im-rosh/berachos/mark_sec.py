import json,re
F=json.load(open('/home/claude/br/flow.json',encoding='utf-8')); n=0
for k in 'RS':
    T=F[k]
    for i,t in enumerate(T):
        x=re.sub('<[^>]+>','',t['h']).strip()
        if not re.fullmatch(r"(מתני['׳]|גמ['׳]|מתני)",x): continue
        prev=re.sub('<[^>]+>','',T[i-1]['h']).strip() if i else ':'
        if 'class="dh"' in t['h'] or prev.endswith(':'):
            t['h']='<b class="dh sec">'+x+'</b>'; n+=1
json.dump(F,open('/home/claude/br/flow.json','w',encoding='utf-8'),ensure_ascii=False); print('sec',n)
