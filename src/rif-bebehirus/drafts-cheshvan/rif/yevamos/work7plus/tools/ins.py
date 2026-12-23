# usage: ins.py file spec
# spec lines: N|after|token  -> insert <<token>> after first 'after' in line N
#             N|$|text      -> append text at end of line N
#             N|+|text      -> insert new line with text after line N
import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
adds={}
bad=0
for s in open(sys.argv[2],encoding='utf-8').read().split('\n'):
    if not s.strip() or s.startswith('//'): continue
    n,after,tok=s.split('|',2); n=int(n)
    if after=='$': L[n-1]+=tok; continue
    if after=='+': adds.setdefault(n,[]).append(tok); continue
    l=L[n-1]
    i=l.find(after)
    if i<0: print('NOTFOUND',n,after); bad+=1; continue
    j=i+len(after)
    L[n-1]=l[:j]+'<<'+tok+'>>'+l[j:]
for n in sorted(adds,reverse=True):
    L[n:n]=adds[n]
open(sys.argv[3] if len(sys.argv)>3 else sys.argv[1],'w',encoding='utf-8').write('\n'.join(L))
print('bad',bad)
