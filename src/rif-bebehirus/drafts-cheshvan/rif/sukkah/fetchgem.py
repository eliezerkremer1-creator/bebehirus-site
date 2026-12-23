import json,re,sys,subprocess,urllib.parse
out=open(sys.argv[1],'w',encoding='utf-8')
def heb(n):
    s=''
    for v,c in [(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: s+=c; n-=v
    return s.replace('יה','טו').replace('יו','טז')
for d in range(2,57):
    for a in 'ab':
        ref=f'Sukkah.{d}{a}'
        r=subprocess.run(['curl','-sS','https://www.sefaria.org/api/texts/'+ref+'?context=0&commentary=0'],capture_output=True,text=True)
        try: j=json.loads(r.stdout)
        except Exception: print('fail',ref); continue
        he=j.get('he',[])
        if isinstance(he,str): he=[he]
        t=' '.join(he)
        t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t)
        out.write(f'## {heb(d)}{"." if a=="a" else ":"}\n{t}\n')
        print(ref,len(t),file=sys.stderr)
