"""gem.py Masechet daf [word ...] : fetch Gemara daf from Sefaria (cached), print plain text or context of words"""
import sys,os,json,re,subprocess,urllib.parse
D=os.path.join(os.path.dirname(__file__),'gem')
os.makedirs(D,exist_ok=True)
def get(mas,daf):
    f=os.path.join(D,f'{mas}.{daf}.txt')
    if os.path.exists(f): return open(f).read()
    out=''
    for ver in ['Wikisource Talmud Bavli','William Davidson Edition - Vocalized Aramaic']:
        url=f'https://www.sefaria.org/api/v3/texts/{mas}.{daf}?version=hebrew|'+urllib.parse.quote(ver)
        r=subprocess.run(['curl','-sS',url],capture_output=True,text=True).stdout
        try:
            d=json.loads(r); t=d['versions'][0]['text']
        except Exception: continue
        if isinstance(t,list): t=' '.join(x if isinstance(x,str) else ' '.join(x) for x in t)
        t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t)
        if t.strip(): out=t; break
    open(f,'w').write(out); return out
if __name__=='__main__':
    mas,daf=sys.argv[1],sys.argv[2]
    t=get(mas,daf)
    if len(sys.argv)==3: print(t)
    for w in sys.argv[3:]:
        for m in re.finditer(re.escape(w),t): print('...',t[max(0,m.start()-150):m.end()+150],'...\n')
