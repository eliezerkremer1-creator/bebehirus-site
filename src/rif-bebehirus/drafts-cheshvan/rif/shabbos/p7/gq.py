import re,sys
t=open('/home/claude/rif/shabbos/p7/gem_plain.txt',encoding='utf-8').read()
for q in sys.argv[1:]:
    for m in re.finditer(q,t): print('>>',t[max(0,m.start()-80):m.end()+60].replace('\n',' / '))
