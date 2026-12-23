import re,sys,glob,collections
sys.path.insert(0,'.')
from wd import mine
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
C=collections.Counter()
for f in glob.glob(S+'rifall/*.txt')+glob.glob(S+'rashi_all/*.txt'):
    t=re.sub(r'<[^>]+>',' ',open(f,encoding='utf-8').read())
    t=re.sub(r'[֑-ׇ]','',t)
    C.update(w.strip('\'"') for w in re.sub(r'[^א-ת"\' ]',' ',t).split())
for p in sys.argv[1:]:
    ws=mine(p); r=[w for w in ws if C[w]<=1]
    print(p, ' '.join(r))
