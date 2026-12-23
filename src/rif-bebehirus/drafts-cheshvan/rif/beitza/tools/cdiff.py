import sys,re,difflib
src=open('/home/claude/rif/beitza/tools/wdiff.py').read().split("a=words_raw")[0].replace("mine,raw=sys.argv[1],sys.argv[2]","")
exec(src)
a=words_raw(open(sys.argv[2]).read()); b=words_mine(open(sys.argv[1]).read())
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,'RAW:',' '.join(a[max(0,i1-4):i2+4]),'|| MINE:',' '.join(b[max(0,j1-4):j2+4]))
