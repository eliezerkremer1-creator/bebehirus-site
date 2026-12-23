# usage: autofix.py N "name" "ordinal"  (inside pN) -- rebuild; for each OFFPAGE rashi/hagaha call add '!' (column break) to its source line
import re,subprocess,sys
N,name,ordn=sys.argv[1:4]
for it in range(8):
    subprocess.run(['./make.sh',N],capture_output=True)
    out=subprocess.run(['./build.sh',N,name,ordn],capture_output=True,text=True).stdout
    m=re.search(r'OFFPAGE (\[.*\])',out); bad=eval(m.group(1))
    print('iter',it,bad, out.strip().splitlines()[-2:])
    if not bad: break
    txt=open(f'rif{N}.txt',encoding='utf-8').read().split('\n')
    # map rashi number -> txt line ; hagaha number -> txt line (the line before the % line)
    rmap={};hmap={};n=0;h=0;last=None
    for i,l in enumerate(txt):
        if l.startswith('%'):
            h+=1; hmap[h]=last; continue
        if l.startswith(('#','@','&')) or not l.strip(): continue
        last=i
        for mm in re.finditer(r'(?:<<.*?>>)+',l): n+=1; rmap[n]=i
    src=open(f'rif{N}.src',encoding='utf-8').read().split('\n')
    for c,_,_ in bad:
        k=int(re.sub(r'\D','',c)); i=(rmap if c.startswith('c') else hmap)[k]
        plain=re.sub(r'<<.*?>>','',txt[i]).split('^^')[0].lstrip('!')
        hits=[j for j,s in enumerate(src) if s.lstrip('!').strip()==plain.strip()]
        if not hits:
            hits=[j for j,s in enumerate(src) if s.strip() and s.lstrip('!').strip() in plain]
        if len(hits)!=1: print('cannot map',c,plain[:60],len(hits)); continue
        j=hits[0]
        if src[j].startswith('!'): print('already broken',c,src[j][:50]); continue
        src[j]='!'+src[j]; print('break before',c,src[j][:60])
    open(f'rif{N}.src','w',encoding='utf-8').write('\n'.join(src))
