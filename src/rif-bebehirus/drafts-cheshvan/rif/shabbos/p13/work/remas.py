import re,sys
sys.path.insert(0,'.')
exec(open('refchk.py').read().split('for n,l in enumerate')[0])
import q
seen=set()
for p in sys.argv[1:]:
    for n,l in enumerate(open(f'/home/claude/rif/shabbos/p{p}/rif{p}.txt',encoding='utf-8'),1):
        if '^^' not in l: continue
        ref=l.split('^^',1)[1]
        for k,v in show(ref):
            if not k.startswith('SA') or k in seen: continue
            seen.add(k); ch,ss=k.split()[1],k.split()[2]; s,se=map(int,ss.split(':'))
            t=q.sa(ch,s,se) or ''
            # print rema glosses and tail beyond 700 chars
            rem=[m.group(0) for m in re.finditer(r'(הגה|\(הגה|ויש אומרים|וי"א|ויש מי ש|יש מי ש|ויש מחמירין|ויש מקילין|וכן נוהגין|ונוהגין|נהגו)[^:]*',t)]
            if rem or len(t)>600:
                print(f'p{p} L{n} {k} len={len(t)}')
                for r in rem: print('    *',r[:400])
