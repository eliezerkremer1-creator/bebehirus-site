import json,sys,re,urllib.request,urllib.parse
ref,pat=sys.argv[1],sys.argv[2]
u="https://www.sefaria.org/api/v3/texts/"+urllib.parse.quote(ref)+"?version=hebrew"
d=json.load(urllib.request.urlopen(u))
t=d['versions'][0]['text']
def flat(x): return ' '.join(flat(i) for i in x) if isinstance(x,list) else x
t=re.sub('<[^>]+>','',flat(t)); t=re.sub(r'[֑-ׇ]','',t)
for m in re.finditer(pat,t): print(ref,'::',t[max(0,m.start()-120):m.end()+120]); print()
