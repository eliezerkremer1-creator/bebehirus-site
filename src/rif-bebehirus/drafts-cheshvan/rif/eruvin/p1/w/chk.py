# usage: chk.py mine.txt raw.txt
import re,sys,difflib,glob
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
mine=open(sys.argv[1],encoding='utf-8').read(); raw=open(sys.argv[2],encoding='utf-8').read()
def words(t):
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r'[.,:;?!"()\[\]\-–—{}]',' ',t)
    return t.split()
r=re.sub(r'<h2>.*?</h2>',' ',raw)
r=re.sub(r"<b><big>(מתני'|גמ')</big></b>",' ',r)
r=re.sub(r'<b>סליקו להו[^<]*</b>',' ',r)
r=re.sub(r'<i data-commentator[^>]*></i>','',r); r=re.sub(r'<sup[^>]*>.*?</sup>','',r)
r=re.sub(r'<[^>]+>','',r)
r=re.sub(r'\((?:ב?דף|חולין|סוטה|שבת|ברכות|פסחים|ביצה|לקמן)[^)]*\)',' ',r)
r=re.sub(r'\((?:שמות|ויקרא|במדבר|דברים|בראשית)[^)]*\)',' ',r)
R=words(r)
rashi=[];hg=[];L=[]
for ln in mine.split('\n'):
    if ln.startswith('@') or ln.startswith('#'): continue
    if ln.startswith('%'): hg.append(ln[1:]); continue
    rashi+=re.findall(r'<<(.+?)\|(.+?)>>',ln)
    ln=re.sub(r'<<.+?>>','',ln); ln=re.sub(r'\^\^.*$','',ln)
    ln=re.sub(r'\{[^}]*\}',' ',ln); ln=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r' \1 ',ln)
    L.append(ln.replace('**',''))
M=words(' '.join(L))
sm=difflib.SequenceMatcher(None,R,M,autojunk=False); nd=0
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op!='equal':
        nd+=1; print('DIFF',op,'RAW:',' '.join(R[max(0,a1-3):a2+3]),'| MINE:',' '.join(M[max(0,b1-3):b2+3]))
print('words raw',len(R),'mine',len(M),'diffs',nd)
allr=''
for f in glob.glob(SP+'rashi_all/*.txt')+[SP+'rashi_eruvin.txt']:
    allr+=re.sub(r'<[^>]+>',' ',open(f,encoding='utf-8').read()).replace("''",'"')
allr=re.sub(r'\s+',' ',allr)
bad=0
for dh,tx in rashi:
    if tx not in allr or dh not in allr: bad+=1; print('RASHI NOT VERBATIM:',dh,'|',tx[:70])
print('rashi notes',len(rashi),'bad',bad)
def plain(t): return re.sub(r'\s+',' ',re.sub(r'[֑-ׇ]','',re.sub(r'<[^>]+>',' ',t)).replace("''",'"'))
srcs=plain(''.join(open(f,encoding='utf-8').read() for f in glob.glob(SP+'sa_*.txt')+glob.glob(SP+'rmb_all/*.txt')))
for h in hg:
    tx=h.split('|')[0]
    print('HAGAHA', 'OK' if tx in srcs else 'NOT VERBATIM', tx[:60])
