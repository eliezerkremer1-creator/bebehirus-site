import re,glob,sys,pickle,os
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def plain(t): return re.sub(r'[֑-ׇ]','',re.sub(r'<[^>]+>','',t)).replace("''",'"')
CACHE='/home/claude/rif/yoma/tools/idx.pkl'
def build():
    import lib
    U=[]
    for ch,nm in [('oc','או"ח'),('yd','יו"ד'),('eh','אה"ע'),('cm','חו"מ')]:
        for (a,b),v in lib.sa(ch).items(): U.append((f'שו"ע {nm} {a}:{b}',plain(v)))
    for f in glob.glob(SP+'rmb_all/הלכות *.txt'):
        nm=os.path.basename(f)[6:-4]
        for (a,b),v in lib.rm(nm).items(): U.append((f'רמב"ם {nm} {a},{b}',v))
    pickle.dump(U,open(CACHE,'wb')); return U
def build_old():
    U=[]
    for f,nm in [('sa_oc.txt','או"ח'),('sa_yd.txt','יו"ד'),('sa_אבן העזר.txt','אה"ע'),('sa_חושן משפט.txt','חו"מ')]:
        t=open(SP+f).read()
        sim=re.split(r'<h2>סימן ([^<]*)</h2>',t)
        for i in range(1,len(sim),2):
            b=plain(sim[i+1])
            for m in re.finditer(r'\((\S{1,4})\)(.*?)(?=\(\S{1,4}\)|$)',b,re.S):
                U.append((f'שו"ע {nm} {sim[i].strip()}:{m.group(1)}',m.group(2).strip()))
    for f in glob.glob(SP+'rmb_all/*.txt'):
        nm=os.path.basename(f)[:-4].replace('הלכות ','')
        t=open(f).read()
        chs=re.split(r'<h2>פרק ([^<]*)</h2>',t)
        for i in range(1,len(chs),2):
            b=plain(chs[i+1])
            for m in re.finditer(r'\((\S{1,4})\)(.*?)(?=\(\S{1,4}\) |$)',b,re.S):
                U.append((f'רמב"ם {nm} {chs[i].strip()},{m.group(1)}',m.group(2).strip()))
    pickle.dump(U,open(CACHE,'wb')); return U
def load(): return pickle.load(open(CACHE,'rb')) if os.path.exists(CACHE) else build()
if __name__=='__main__':
    U=load(); a=sys.argv[1:]
    if a and a[0]=='-g':   # get by ref prefix
        for r in a[1:]:
            for k,v in U:
                if k==r: print(k,'::',v,'\n')
        sys.exit()
    for k,v in U:
        if all(x in v for x in a): 
            i=v.find(a[0]); print(k,'::',v[max(0,i-120):i+220].replace('\n',' '),'\n')
