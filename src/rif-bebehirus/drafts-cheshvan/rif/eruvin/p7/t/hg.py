import sys,re
sys.path.insert(0,'/home/claude/rif/eruvin/p7/t')
from sa import load
S=load(); allsa='\n'.join(S.values())
for ln in open(sys.argv[1]).read().split('\n'):
    if ln.startswith('%'):
        txt=ln[1:].split('|')[0]
        print('OK ' if txt in allsa else 'NOT FOUND ', txt[:60])
