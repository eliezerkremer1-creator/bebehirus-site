import json,sys,urllib.request,urllib.parse,re,os,ssl
# usage: fetch.py Masechet from to outfile   (daf ints; both amudim)
HEB="אבגדהוזחטיכלמנסעפצק"
def heb(n):
    s=''
    for v,c in [(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: s+=c; n-=v
    return s.replace('יה','טו').replace('יו','טז')
ctx=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
m,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
o=open(out,'w')
for d in range(a,b+1):
    for am in 'ab':
        u="https://www.sefaria.org/api/v3/texts/%s.%d%s?version=%s"%(m,d,am,urllib.parse.quote("hebrew|Wikisource Talmud Bavli"))
        try: j=json.load(urllib.request.urlopen(u,context=ctx,timeout=60))
        except Exception as e: print('ERR',d,am,e); continue
        t=j['versions'][0]['text'] if j['versions'] else []
        if isinstance(t,list): t='\n'.join(x if isinstance(x,str) else ' '.join(x) for x in t)
        t=re.sub(r'<[^>]+>','',t)
        o.write('<h3>דף %s - %s</h3>\n%s\n'%(heb(d),'א' if am=='a' else 'ב',t))
print('ok')
