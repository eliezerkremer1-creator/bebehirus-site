import sys,re,glob
# usage: ram.py <hilchos substring> <regex>
for f in glob.glob('/home/claude/tur/yd/src/rambam/*'+sys.argv[1]+'*'):
    p=h=''
    for l in open(f):
        if l.startswith('@@P'): p=l[4:].strip(); continue
        if l.startswith('@@H'): h=l[4:].strip(); continue
        if re.search(sys.argv[2],l): print(f.split('/')[-1][:-4],'|',p.split('-')[-1].strip(),h,'|',l.strip()[:90])
