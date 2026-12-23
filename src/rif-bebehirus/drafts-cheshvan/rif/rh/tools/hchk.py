import re,sys,glob
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def cl(t): 
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t); return re.sub(r'\s+',' ',t)
src=' '.join(cl(open(f).read()) for f in glob.glob(S+'rmb_all/*.txt')+[S+'sa_oc.txt',S+'sa_yd.txt',S+'sa_אבן העזר.txt',S+'sa_חושן משפט.txt'])
for f in sys.argv[1:]:
    for ln in open(f):
        if ln.startswith('%'):
            tx=ln[1:].split('|')[0].strip()
            print(f, 'OK' if tx in src else 'NOT FOUND', tx[:60])
