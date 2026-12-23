import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t_lib import rashi_list
mas='יבמות'; args=sys.argv[1:]
if args and args[0].startswith('m='): mas=args[0][2:]; args=args[1:]
for spec in args:
    amud,dh=spec.split(':',1)
    for a,b in rashi_list(mas,amud):
        if dh in a: print(f'[{amud}] <{a}> {b}\n')
