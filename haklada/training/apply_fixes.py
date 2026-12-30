# Usage: python3 -I apply_fixes.py <work dir> ; corr/*.txt lines:  "@<shiur id>"  then  "<piece no>|wrong=>right|..." ; pieces not listed are left out
import json,os,re,sys,glob
os.chdir(sys.argv[1]); os.makedirs('fixed',exist_ok=True); tot=0
G=dict(l.rstrip('\n').split('=') for l in open('corr/global.tsv'))   # words that are always corrected the same way
for f in sorted(glob.glob('corr/*.txt')):
    data={};i=None
    for ln in open(f):
        ln=ln.strip('\n')
        if ln.startswith('@'): i=ln[1:].strip(); C=json.load(open('chunks/%s.json'%i)); data[i]=[]; continue
        if not ln.strip(): continue
        p=ln.split('|'); c=C[int(p[0])]; t=c['heard']
        for r in p[1:]:
            a,b=r.split('=>')
            if a not in t: print('NOT FOUND',i,p[0],a); continue
            t=t.replace(a,b)
        t=re.sub(r"[א-ת][א-ת'״׳]*",lambda m:G.get(m[0],m[0]),t)
        data[i].append({**c,'t':' '.join(t.split()),'score':100})
    for i,o in data.items():
        json.dump(o,open('fixed/%s.json'%i,'w'),ensure_ascii=False,indent=0); m=sum(x['e']-x['s'] for x in o)/60; tot+=m; print(i,len(o),'%.1f min'%m)
print('total %.1f min'%tot)
