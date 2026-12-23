import re,sys,difflib,glob
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
raw=open(sys.argv[1],encoding='utf-8').read(); mine=open(sys.argv[2],encoding='utf-8').read()
def norm(t,israw):
    if israw:
        t='\n'.join(l.split(' ',1)[1] if ' ' in l else '' for l in t.split('\n'))
        t=re.sub(r'<b>סליקו להו[^<]*</b>','',t)
        t=re.sub(r'<h2>.*?</h2>','',t); t=re.sub(r'<[^>]+>','',t)
        t=re.sub(r'\((דף [^)]*|[^)]*[׳״][^)]*|שמואל ב כא)\)','',t)
        t=re.sub(r"^\s*(מתני'|גמ')",'',t,flags=re.M)
        t=re.sub(r"(?<=\s)(מתני'|גמ')(?=\s)",' ',t)
    else:
        t=re.sub(r'<<.*?>>','',t); t=re.sub(r'\^\^[^\n]*','',t)
        t=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',t)
        t=re.sub(r'\{[^}]*\}','',t)
        t=re.sub(r'^[@#%].*$','',t,flags=re.M)
        t=t.replace('**','')
    t=re.sub(r'[,;:.\-!?"]',' ',t)
    t=t.replace('"',' ')
    return t.split()
a=norm(raw,1); b=norm(mine,0)
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print('DIFF',op,' '.join(a[max(0,i1-3):i2+2]),' ==> ',' '.join(b[max(0,j1-3):j2+2]))
# rashi
RA={}
for f in glob.glob(SP+'rashi_all/*.txt'):
    RA[f]=open(f,encoding='utf-8').read().replace("''",'"')
allr='\n'.join(RA.values())
for dh,tx in re.findall(r'<<(.+?)\|(.+?)>>',mine):
    ok=False
    for t in [RA[SP+'rashi_all/עירובין.txt']]+list(RA.values()):
        if tx in t and re.sub(r"^(מתני'|גמ')\s*","",dh) in t: ok=True;break
    if not ok: print('RASHI NOT FOUND',dh,'|',tx[:60])
# hagahot
srcs=[open(SP+f,encoding='utf-8').read() for f in ['sa_oc.txt','sa_yd.txt','sa_אבן העזר.txt','sa_חושן משפט.txt','tur_oc.txt','by.txt']]
srcs+= [re.sub(r'[֑-ׇ]','',open(f,encoding='utf-8').read()) for f in glob.glob(SP+'rmb_all/*.txt')]
def cl(t): t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>','',t); return re.sub(r'\s+',' ',t)
S=[cl(x) for x in srcs]
for l in re.findall(r'^%(.*?)\|',mine,flags=re.M):
    x=re.sub(r'\s+',' ',l.strip())
    if not any(x in t for t in S): print('HAGAHA NOT VERBATIM',x[:80])
print('checked')
