import json,urllib.request,re,sys,html
def get(ref):
    u="https://www.sefaria.org/api/v3/texts/%s?version=hebrew|William%%20Davidson%%20Edition%%20-%%20Vocalized%%20Aramaic"%ref
    u="https://www.sefaria.org/api/v3/texts/%s?version=hebrew"%ref
    d=json.load(urllib.request.urlopen(u,timeout=60))
    t=d['versions'][0]['text']
    def fl(x):
        return " ".join(fl(y) for y in x) if isinstance(x,list) else x
    t=fl(t)
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t)
    return html.unescape(t)
mas=sys.argv[1]; out=open(sys.argv[2],'w')
for a in sys.argv[3:]:
    out.write("@@%s\n%s\n"%(a,get(mas+"."+a)))
