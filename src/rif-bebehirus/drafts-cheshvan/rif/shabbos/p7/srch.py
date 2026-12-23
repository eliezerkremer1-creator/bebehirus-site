import re,sys,pickle,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
NK=re.compile(r'[֑-ׇ]')
def clean(t): return NK.sub('',re.sub(r'<[^>]+>','',t))
def load():
    pk='/home/claude/rif/shabbos/p7/idx.pkl'
    if os.path.exists(pk): return pickle.load(open(pk,'rb'))
    D=[]
    t=open(S+'/sa_oc.txt',encoding='utf-8').read()
    parts=re.split(r'<h2>סימן ([^<]*)</h2>',t)
    for i in range(1,len(parts),2):
        for m in re.finditer(r'\((\S{1,4})\) (.*?)(?=\n\(\S{1,4}\) |\Z)',parts[i+1],re.S):
            D.append(('SA %s:%s'%(parts[i],m.group(1)),clean(m.group(2)),m.group(2)))
    for f in ['שבת','עירובין','שביתת עשור','שביתת יום טוב','תפילה']:
        t=open(S+'/rmb_%s.txt'%f,encoding='utf-8').read()
        parts=re.split(r'<h2>פרק ([^<]*)</h2>',t)
        for i in range(1,len(parts),2):
            for m in re.finditer(r'\((\S{1,4})\) (.*?)(?=\n\(\S{1,4}\) |\Z)',parts[i+1],re.S):
                D.append(('RMB %s %s:%s'%(f,parts[i],m.group(1)),clean(m.group(2)),m.group(2)))
    pickle.dump(D,open(pk,'wb')); return D
D=load()
if __name__=='__main__':
    pref=sys.argv[1]; terms=sys.argv[2:]
    for k,c,r in D:
        if k.startswith(pref) and all(re.search(x,c) for x in terms):
            print(k,'::',c[:600]); print()
