import sys,glob,os,re
from lib import sa,rm,SP
T=[]
for ch in ['oc','yd','eh','cm']: T+=list(sa(ch).values())
for f in glob.glob(SP+'rmb_all/הלכות *.txt'):
    T+=list(rm(os.path.basename(f)[6:-4]).values())
ALL='\n'.join(T)
for ln in open(sys.argv[1],encoding='utf-8'):
    if ln.startswith('%'):
        tx=ln[1:].split('|')[0].strip()
        print('OK ' if tx in ALL else 'NOT FOUND ', tx[:60])
