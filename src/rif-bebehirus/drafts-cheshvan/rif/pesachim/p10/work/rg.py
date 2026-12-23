import re,sys,glob
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def clean(x): return re.sub(r'[\u200e\u200f]','',re.sub(r'[֑-ׇ]','',re.sub(r'<[^>]+>','',x)))
def units():
    for f in glob.glob(S+'rmb_all/*.txt'):
        t=clean(open(f).read()); name=f.split('/')[-1][:-4]
        parts=re.split(r'\n(פרק \S+)\n',t)
        if len(parts)<3: parts=re.split(r'(פרק \S+)\n',t)
        for i in range(1,len(parts),2):
            for m in re.finditer(r'\((\S{1,3})\)([^\n]*)',parts[i+1]):
                yield 'רמב"ם '+name,parts[i].split()[1],m.group(1),m.group(2)
    for f,n in [('sa_oc.txt','או"ח'),('sa_yd.txt','יו"ד'),('sa_אבן העזר.txt','אה"ע'),('sa_חושן משפט.txt','חו"מ')]:
        t=open(S+f).read(); parts=[clean(x) for x in re.split(r'<h2>(סימן [^<]*)</h2>',t)]
        for i in range(1,len(parts),2):
            for m in re.finditer(r'\((\S{1,3})\)([^\n]*)',parts[i+1]):
                yield 'שו"ע '+n,parts[i].split()[1]+'/'+str((i+1)//2),m.group(1),m.group(2)
pats=sys.argv[1:]
for a,b,c,d in units():
    if all(re.search(p,d) for p in pats): print(a,b,c,'::',d[:300]); print()
