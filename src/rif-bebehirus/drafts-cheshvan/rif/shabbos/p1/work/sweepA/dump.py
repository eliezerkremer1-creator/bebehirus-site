import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
cache={}
def load(f):
    if f in cache: return cache[f]
    t=open(SP+f).read()
    sim=re.split(r'<h2>(סימן [^<]*)</h2>',t)
    S={}
    for i in range(1,len(sim),2):
        S[sim[i].split()[1]]=re.sub(r'<[^>]+>','',sim[i+1])
    cache[f]=S; return S
def seif(f,k):
    s,se=k.split(':'); b=load(f).get(s,'')
    m=re.search(r'(?:^|\n)\('+se+r'\) (.*?)(?=\n\(\S{1,3}\) |$)',b,re.S)
    return m.group(1).strip() if m else 'NONE'
if __name__=="__main__":
  pass
rows=[l.rstrip('\n').split('\t') for l in open('/home/claude/rif/sweep/shabbosA.tsv')]
sel=sys.argv[1]
n=0
for r in rows:
    if sel not in r[0] or 'pre_print' in r[0]: continue
    n+=1
    f,ln,sf,fl=r[0],int(r[1].split()[1]),r[2],r[3]
    L=open('/home/claude/rif/'+f).read().split('\n')
    fn,k=sf.split()
    print(f'##### {n} {f}:{ln} {sf} {fl}')
    for i in range(max(0,ln-4),min(len(L),ln+3)):
        print(('>> ' if i==ln-1 else '   ')+L[i][:700])
    print('SEIF:',seif(fn,k)[:2500]); print()
