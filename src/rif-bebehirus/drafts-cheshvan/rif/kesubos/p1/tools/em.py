# usage: em.py in spec out ; spec: substr<TAB>ref  -> append ^^ref to the line containing substr (ignoring <<..>> notes)
#                            substr<TAB>%%... or %... -> insert hagaha line after that line
import sys,re
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
def plain(l): return re.sub(r'<<.*?>>','',l)
err=0
for ln in open(sys.argv[2],encoding='utf-8').read().split('\n'):
    if not ln.strip() or ln.startswith('//'): continue
    sub,tag=ln.split('\t',1)
    n=1
    m=re.search(r'##(\d+)$',sub)
    if m: n=int(m.group(1)); sub=sub[:m.start()]
    hits=[i for i,l in enumerate(L) if sub in plain(l) and not l.startswith('%')]
    if len(hits)<n: print('NOT FOUND',sub); err+=1; continue
    if len(hits)>1 and not m: print('AMBIG',sub,len(hits))
    i=hits[n-1]
    if tag.startswith('%'):
        j=i+1
        while j<len(L) and L[j].startswith('%'): j+=1
        L.insert(j,tag)
    else:
        if '^^' in L[i]: print('ALREADY EM',sub)
        L[i]=L[i]+'^^'+tag
open(sys.argv[3],'w',encoding='utf-8').write('\n'.join(L))
print('em errors',err)
