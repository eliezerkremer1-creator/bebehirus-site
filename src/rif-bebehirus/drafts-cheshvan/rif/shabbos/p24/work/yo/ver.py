import re
S0='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
src={k:re.sub(r'<[^>]+>','',open(S0+v,encoding='utf-8').read()) for k,v in {'oc':'sa_oc.txt','yd':'sa_yd.txt'}.items()}
for n in [10,15,16,18,19,20,21,22,23,24]:
    for l in open(f'/home/claude/rif/shabbos/p{n}/rif{n}.txt',encoding='utf-8'):
        if l.startswith('%') and ('ובסתם' in l or 'שדים' in l or 'מן השד' in l or 'לפסוק כמה' in l or 'אשה לא תמול' in l):
            lash=l[1:].split('|')[0]; k='yd' if 'יו"ד' in l.split('|')[1] else 'oc'
            print(n, lash in src[k], lash[:40])
        for q in re.findall(r'"([^"]{40,})"', l) if ('והרמ"א שם' in l or 'בשם יש אומרים' in l) else []:
            print(n,'Q',q in src['oc'] or q in src['yd'], q[:40])
