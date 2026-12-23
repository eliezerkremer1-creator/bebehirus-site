import json,re,os,sys,urllib.request,urllib.parse,concurrent.futures as cf
N={'ber':('Berakhot',2,64),'zev':('Zevachim',2,120),'men':('Menachot',2,110),'chul':('Chullin',2,142),'bech':('Bekhorot',2,61),'ara':('Arakhin',2,34),'tem':('Temurah',2,34),'ker':('Keritot',2,28),'mei':('Meilah',2,22),'tam':('Tamid',25,33),'nid':('Niddah',2,73)}
OUT='/home/claude/sef'; os.makedirs(OUT,exist_ok=True)
def get(job):
    mk,name,d,a=job; fn=f'{OUT}/{mk}_{d}{a}.json'
    if os.path.exists(fn): return
    u='https://www.sefaria.org/api/v3/texts/'+urllib.parse.quote(f'{name}.{d}{a}')+'?version='+urllib.parse.quote('hebrew|Wikisource Talmud Bavli')
    for k in range(3):
        try:
            t=urllib.request.urlopen(u,timeout=60).read(); open(fn,'wb').write(t); return
        except Exception as e: err=e
    print('FAIL',fn,err)
jobs=[(mk,n,d,a) for mk,(n,s,e) in N.items() for d in range(s,e+1) for a in 'ab']
with cf.ThreadPoolExecutor(8) as ex: list(ex.map(get,jobs))
print('done',len(os.listdir(OUT)))
