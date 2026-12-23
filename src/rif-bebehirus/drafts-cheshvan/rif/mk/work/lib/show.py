import sys; sys.path.insert(0,'/home/claude/rif/mk/work/lib'); import srcs
# usage: show.py sa yd 334 [334b..]  |  show.py rm 'תלמוד תורה' ז
kind=sys.argv[1]
if kind=='sa':
    S=srcs.sa_load(sys.argv[2])
    for sim in sys.argv[3:]:
        for k,v in S.items():
            if k[0]==sim: print(f'[{k[0]}:{k[1]}] {v}')
else:
    R=srcs.rm_load(sys.argv[2])
    for c in sys.argv[3:]:
        for k,v in R.items():
            if k[0]==c: print(f'[{k[0]},{k[1]}] {v}')
