import sys,re
F=sys.argv[1]; L=open(F).read().split('\n'); ch=0
def key(seg):
    if seg.startswith('שו"ע') or seg.startswith('רמ"א'):
        for i,c in enumerate(['יו"ד','אה"ע','חו"מ']):
            if c in seg.split()[1:2]: return 1+i
        return 0
    if seg.startswith('רמב"ם'): return 10
    return 5
for i,l in enumerate(L):
    if '^^' in l:
        a,b=l.split('^^',1); segs=[s.strip() for s in b.split('·')]
        ns=sorted(list(dict.fromkeys(segs)),key=key)
        if ns!=segs: L[i]=a+'^^'+' · '.join(ns); ch+=1
open(F,'w').write('\n'.join(L)); print('reordered',ch)
