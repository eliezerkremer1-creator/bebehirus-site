import json,re,os,subprocess,sys,urllib.parse
C='/home/claude/siddur/tn'
def fetch(ref):
    fn=os.path.join(C,ref.replace(' ','_').replace(':','-')+'.json')
    if not os.path.exists(fn):
        u='https://www.sefaria.org/api/v3/texts/'+urllib.parse.quote(ref)+'?version=hebrew|Miqra_according_to_the_Masorah'
        subprocess.run(['curl','-s','-o',fn,u])
    return json.load(open(fn))
def clean(t):
    import html as _h
    t=re.sub(r'<[^>]+>','',t)
    t=_h.unescape(_h.unescape(t)).replace('\xa0',' ').replace('\u2009',' ')
    t=re.sub(r'\(([^)]*)\)\s*\[([^\]]*)\]',r'\2',t)  # ketiv (x) [keri]
    t=re.sub(r'\[([^\]]*)\]\s*\(([^)]*)\)',r'\1',t)  # [keri] (ketiv)
    t=re.sub(r'\{[^}]*\}','',t)
    t=re.sub(r'[֑-ֽ֯͏]','',t)
    t=t.replace('׀','').replace('׀','')
    return re.sub(r'\s+',' ',t).strip()
def verses(ref):
    d=fetch(ref)
    v=d['versions'][0]['text']
    def flat(x):
        if isinstance(x,str): return [x]
        o=[]
        for y in x: o+=flat(y)
        return o
    return [clean(x) for x in flat(v)]
if __name__=='__main__':
    for r in sys.argv[1:]:
        print(r,'::',' '.join(verses(r)))
