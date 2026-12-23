import re,sys,glob,os
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
src=''
for f in ['sa_oc.txt','sa_yd.txt','sa_אבן העזר.txt','sa_חושן משפט.txt','tur_oc.txt']+glob.glob(SP+'rmb_all/*.txt'):
    p=f if f.startswith('/') else SP+f
    if os.path.exists(p): src+=open(p,encoding='utf-8').read()+'\n'
src=re.sub(r'<i [^>]*></i>','',src); src=re.sub(r'<[^>]+>',' ',src); src=re.sub(r'[֑-ׇ]','',src)
def nz(s): return re.sub(r'\s+',' ',s).replace(' :',':').strip()
src=nz(src)
for n,ln in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    if ln.startswith('%'):
        lash=ln[1:].split('|')[0]
        parts=[nz(x) for x in re.split(r'\s*\.\.\.\s*',lash)]
        ok=all(p in src for p in parts)
        print(n,'OK' if ok else 'NOT VERBATIM',lash[:70])
