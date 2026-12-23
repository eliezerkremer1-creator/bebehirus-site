#!/usr/bin/env python3
# self-checks 2 and 3: rashi notes & hagahot verbatim
import re,sys,glob,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
def clean(t):
    t=re.sub(r' ?\{<small>.*?</small>\}','',t)
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t); return t
def norm(t): return re.sub(r'\s+',' ',t.replace("''",'"').replace('״','"').replace('׳',"'")).strip()
R=norm(' '.join(clean(open(f).read()) for f in glob.glob(S+'/rashi_all/*.txt')+[S+'/rashi_shabbos.txt']))
P=norm(' '.join(clean(open(f).read()) for f in glob.glob(S+'/rmb_all/*.txt')+[S+'/sa_oc.txt',S+'/sa_yd.txt',S+'/sa_אבן העזר.txt',S+'/sa_חושן משפט.txt',S+'/tur_oc.txt',S+'/by.txt']+glob.glob(S+'/rmb_*.txt')))
t=open(sys.argv[1]).read(); bad=0
for m in re.finditer(r'<<([^|>]*)\|([^>]*)>>',t):
    x=norm(m.group(2))
    if x not in R and x.rstrip(':') not in R:
        bad+=1; print('RASHI NOT FOUND:',m.group(1),'|',x[:80])
for m in re.finditer(r'(?m)^%([^|\n]*)\|',t):
    x=norm(m.group(1))
    if x not in P: bad+=1; print('HAGAHA NOT FOUND:',x[:100])
print('rashi',len(re.findall('<<',t)),'hagahot',len(re.findall(r'(?m)^%',t)),'bad',bad)
