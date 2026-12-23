import sys,re
sys.path.insert(0,'/home/claude/rif/eruvin/rr')
_a=sys.argv; sys.argv=[_a[0]]
import q
sys.argv=_a
def g(n):
    s=q.heb(n)
    return s[:-1]+'"'+s[-1] if len(s)>1 else s+"'"
f,ref,approx=sys.argv[1],sys.argv[2],int(sys.argv[3])
key,cs=ref.split()
ch,s=cs.split(':')
L=open(f,encoding='utf-8').read().split('\n')
pat=g(int(ch))+' '+g(int(s))
hits=[i for i,l in enumerate(L) if '^^' in l and pat in l.split('^^',1)[1].split('·')[0]]
# choose hit nearest approx
print('HITS',[h+1 for h in hits])
if not hits: hits=[approx-1]
i=min(hits,key=lambda h:abs(h-approx))
for j in range(max(0,i-6),min(len(L),i+5)):
    print(('>>' if j==i else '  ')+str(j+1)+': '+L[j][:400])
t=q.seif(q.load(q.fm[key]),int(ch),int(s))
print('---SEIF', ref); print(t)
