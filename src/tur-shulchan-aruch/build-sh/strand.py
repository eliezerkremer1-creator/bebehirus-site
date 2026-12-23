import re,glob,os,sys
apply=len(sys.argv)>1
files=[l.strip() for i in range(1,11) for l in open(f'tmp/src_{i}.txt')]+sorted(glob.glob('yd/data/*.txt'))+sorted(glob.glob('eh/data/*.txt'))+sorted(glob.glob('cm/data/*.txt'))
n=0;log=[]
for f in files:
    if not os.path.exists(f): continue
    L=open(f,encoding='utf8').read().split('\n'); out=[];i=0;ch=False
    sa=False
    while i<len(L):
        l=L[i]
        if l.startswith('#SA'): sa=True
        if not sa and l.startswith('L ') and i+1<len(L) and L[i+1].startswith('L '):
            t,_,r=l[2:].partition('@@'); t=t.strip(); r=r.strip()
            if len(t.split())<=3 and not re.search(r'[.,;:?!–״]$',t) and '״' not in t:
                t2,_,r2=L[i+1][2:].partition('@@'); r2=r2.strip()
                if r2.startswith('המשך') or r2==r or not r2 or not r:
                    ref=r or r2
                    new='L '+t+' '+t2.strip()+(' @@ '+ref if ref else '')
                    n+=1; log.append(f"{f.replace('/home/claude/tur/','')}:{i+1} | מוזג: `{t}` + `{t2.strip()[:40]}`")
                    L[i+1]=new; i+=1; ch=True; continue
                else: log.append(f"SKIP {f}:{i+1} {t} [{r}] / [{r2}]")
        out.append(l); i+=1
    if ch and apply: open(f,'w',encoding='utf8').write('\n'.join(out))
print(n); print('\n'.join(log[:400]))
if apply: open('tmp/punct_log_align.md','a',encoding='utf8').write('\n## שורות קצרות שמוזגו לשורה שאחריהן\n'+'\n'.join(x for x in log if not x.startswith('SKIP'))+'\n')
