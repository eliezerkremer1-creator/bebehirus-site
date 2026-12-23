import re,sys,difflib
# usage: wdiff.py raw.txt mine.txt
def norm(t):
    t=re.sub(r'<<.*?>>','',t); t=re.sub(r'\^\^[^\n]*','',t)
    t=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',t)
    t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'\([^)]*דף[^)]*\)','',t)
    t=re.sub(r'\([^)]*[:׳״][^)]*\)','',t)
    t=re.sub(r'^[@#&%].*$','',t,flags=re.M)
    t=re.sub(r'^\d+ ','',t,flags=re.M)
    t=re.sub(r'<h2>.*?</h2>','',t)
    t=t.replace('**','')
    t=re.sub(r'[,;:.\-!?"\[\]()]',' ',t)
    t=t.replace("מתני'",' ').replace("גמ'",' ')
    return t.split()
a=norm(open(sys.argv[1],encoding='utf-8').read()); b=norm(open(sys.argv[2],encoding='utf-8').read())
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,' '.join(a[max(0,i1-3):i2+2]),' ==> ',' '.join(b[max(0,j1-3):j2+2]))
