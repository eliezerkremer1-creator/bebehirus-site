import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def clean(x):
    x=re.sub(r'<[^>]+>','',x); x=re.sub(r'[֑-ׇ]','',x); return x
def sa(chelek,sim):
    f={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}[chelek]
    t=open(S+f).read()
    parts=re.split(r'<h2>(סימן [^<]*)</h2>',t)
    for i in range(1,len(parts),2):
        if parts[i].split()[1]==sim: return clean(parts[i+1])
def rmb(hil,ch):
    t=open(S+'rmb_all/הלכות '+hil+'.txt').read()
    parts=re.split(r'<h2>(פרק [^<]*)</h2>',t)
    if len(parts)<3: parts=re.split(r'\n(פרק \S+)\n',t)
    for i in range(1,len(parts),2):
        if parts[i].split()[1]==ch: return clean(parts[i+1])
if __name__=='__main__':
    k=sys.argv[1]
    if k=='sa': print(sa(sys.argv[2],sys.argv[3]))
    else: print(rmb(sys.argv[2],sys.argv[3]))

def san(chelek,num):
    f={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}[chelek]
    t=open(S+f).read()
    parts=re.split(r'<h2>(סימן [^<]*)</h2>',t)
    return clean(parts[2*num]).replace('‎','').replace('‏','')
def seif(txt,s):
    m=re.search(r'\('+s+r'\)(.*?)(?=\n\(\S{1,3}\) |\Z)',txt,re.S); return m.group(1).strip() if m else None

def sah(chelek,name):
    f={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}[chelek]
    t=open(S+f).read()
    parts=re.split(r'<h2>(סימן [^<]*)</h2>',t)
    for i in range(1,len(parts),2):
        if parts[i].split()[1]==name: return clean(parts[i+1]).replace('‎','').replace('‏','')
