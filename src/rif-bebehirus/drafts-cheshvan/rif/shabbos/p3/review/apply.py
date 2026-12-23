# generic line-based editor: python3 apply.py FILE SPEC.py
# SPEC defines R=[(line, phrase, DH, text)], F=[(line, ref)] (appended, merged with existing ^^), B=[(line, old, new)]
import sys,re
F_,S_=sys.argv[1],sys.argv[2]
L=open(F_).read().split('\n'); ns={}; exec(open(S_).read(),ns)
for n,ph,dh,tx in ns.get('R',[]):
    l=L[n-1]; assert l.count(ph)>=1,(n,ph,l)
    i=l.index(ph)+len(ph)
    # skip if a note already follows
    assert not l[i:].startswith('<<'),(n,'note exists',l)
    L[n-1]=l[:i]+'<<%s|%s>>'%(dh,tx.replace("''",'"'))+l[i:]
for n,old,new in ns.get('B',[]):
    assert L[n-1].count(old)==1,(n,old,L[n-1]); L[n-1]=L[n-1].replace(old,new)
for n,ref in ns.get('F',[]):
    l=L[n-1]
    if '^^' in l: L[n-1]=l+' · '+ref
    else: L[n-1]=l+'^^'+ref
open(F_,'w').write('\n'.join(L)); print('applied',len(ns.get('R',[])),'rashi',len(ns.get('F',[])),'refs',len(ns.get('B',[])),'bold/other')
