import sys,re
sys.path.insert(0,'/home/claude/rif/pesachim/p3/work/tools')
import rsx
# usage: rs.py [masechet=פסחים] daf... [=kw] [-f]
args=sys.argv[1:]; m='פסחים'
if args and not re.match(r'^[א-ת]+[.:]$',args[0]) and not args[0].startswith('=') and args[0]!='-f': m=args.pop(0)
D=rsx.load(m); full='-f' in args; kw=None
for a in args:
    if a=='-f': continue
    if a.startswith('='): kw=a[1:]; continue
    for i,(dh,tx) in enumerate(D.get(a,[])):
        if kw and kw not in dh and kw not in tx: continue
        print(f'{a}#{i} <<{dh}|{tx if full else tx[:130]}>>')
