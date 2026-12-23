# usage: chk.py rif.txt raw.txt [masechtos for rashi, default עירובין]
import re,sys,difflib,os,glob
sys.path.insert(0,'/home/claude/rif/eruvin/p7/t')
from rs import load
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
mine=open(sys.argv[1],encoding='utf-8').read()
raw=open(sys.argv[2],encoding='utf-8').read()
mas=sys.argv[3:] or ['עירובין']
def norm(t):
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r'[.,:;?!"\'()\[\]\-–—]',' ',t)
    return t.split()
r=re.sub(r'^\d+ ','',raw,flags=re.M)
r=re.sub(r'<h2>.*?</h2>','',r)
r=re.sub(r"<b><big>(מתני'|גמ')</big></b>",' ',r)
r=re.sub(r'<b>סליקו להו[^<]*</b>',' ',r)
r=re.sub(r'<[^>]+>','',r)
r=re.sub(r'\((?:דף|מכילתין|סוכה|שבת|פסחים|ביצה|ברכות)[^)]*\)',' ',r)
r=re.sub(r'\((?:במדבר|הושע|שמות|בראשית|ויקרא|דברים|משלי|תהלים|ישעיה|ירמיה|יחזקאל|שמואל|מלכים|איוב|קהלת)[^)]*\)',' ',r)
R=norm(r)
lines=[];rashi=[];hg=[]
for ln in mine.split('\n'):
    if ln.startswith('@') or ln.startswith('#') or ln.startswith('&'): continue
    if ln.startswith('%'): hg.append(ln[1:]); continue
    for m in re.finditer(r'<<(.+?)\|(.+?)>>',ln): rashi.append((m.group(1),m.group(2)))
    ln=re.sub(r'<<.+?>>','',ln); ln=re.sub(r'\^\^.*$','',ln)
    ln=re.sub(r'\{[^}]*\}',' ',ln); ln=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r' \1 ',ln)
    ln=ln.replace('**',''); lines.append(ln)
M=norm(' '.join(lines))
sm=difflib.SequenceMatcher(None,R,M,autojunk=False); nd=0
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op!='equal':
        nd+=1; print('DIFF',op,'RAW:',' '.join(R[max(0,a1-3):a2+3]),'| MINE:',' '.join(M[max(0,b1-3):b2+3]))
print('words raw',len(R),'mine',len(M),'diffs',nd)
allr=''
for ms in mas:
    D=load(ms); allr+='\n'.join(dh+' \n '+tx for L in D.values() for dh,tx in L)+'\n'
bad=0
for dh,tx in rashi:
    if tx not in allr or dh not in allr: bad+=1; print('RASHI NOT VERBATIM:',dh,'|',tx[:80])
print('rashi notes',len(rashi),'bad',bad)
# hagahot
src=''
for f in ['sa_oc.txt','sa_yd.txt','sa_אבן העזר.txt','sa_חושן משפט.txt']:
    t=open(SP+f,encoding='utf-8').read(); t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<[^>]+>','',t); src+=t
for f in glob.glob(SP+'rmb_all/*.txt'):
    t=open(f,encoding='utf-8').read(); t=re.sub(r'[֑-ׇ]','',t); t=re.sub(r'<[^>]+>','',t); src+=t
src=re.sub(r'\s+',' ',src)
for h in hg:
    tx=re.sub(r'\s+',' ',h.split('|')[0])
    print('HAGAHA', 'OK ' if tx in src else 'NOT FOUND', tx[:70])
