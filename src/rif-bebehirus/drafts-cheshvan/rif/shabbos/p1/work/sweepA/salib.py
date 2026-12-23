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
