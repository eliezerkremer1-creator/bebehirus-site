# usage: chk.py rif.txt raw.txt
import re,sys,difflib
sys.path.insert(0,'/home/claude/rif/shabbos/p1/work')
from rs import load
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
mine=open(sys.argv[1],encoding='utf-8').read()
raw=open(sys.argv[2],encoding='utf-8').read()
def norm(t):
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r'[.,:;?!"\'()\[\]\-–—]',' ',t)
    return t.split()
# raw
r=re.sub(r'<h2>.*?</h2>','',raw)
r=re.sub(r"<b><big>(מתני'|גמ')</big></b>",' ',r)
r=re.sub(r'<b>סליקו להו[^<]*</b>',' ',r)
r=re.sub(r'<[^>]+>','',r)
r=re.sub(r'\(דף [^)]*\)',' ',r)
r=re.sub(r'\((?:פסחים|סוכה|שבועות|ביצה|עירובין|ברכות|לקמן|לעיל)[^)]*\)',' ',r)
r=re.sub(r'\([א-ת ]+ [א-ת״׳"\']+(?:[:,][א-ת״׳"\'\-]+)?\)',' ',r)  # pasuk refs
R=norm(r)
# mine
lines=[]
rashi=[];hg=[]
for ln in mine.split('\n'):
    if ln.startswith('@') or ln.startswith('#') : continue
    if ln.startswith('%'):
        hg.append(ln[1:]); continue
    for m in re.finditer(r'<<(.+?)\|(.+?)>>',ln): rashi.append((m.group(1),m.group(2)))
    ln=re.sub(r'<<.+?>>','',ln)
    ln=re.sub(r'\^\^.*$','',ln)
    ln=re.sub(r'\{[^}]*\}',' ',ln)
    ln=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r' \1 ',ln)
    ln=ln.replace('**','')
    lines.append(ln)
M=norm(' '.join(lines))
sm=difflib.SequenceMatcher(None,R,M,autojunk=False)
nd=0
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op!='equal':
        nd+=1
        print('DIFF',op,'RAW:',' '.join(R[max(0,a1-3):a2+3]),'| MINE:',' '.join(M[max(0,b1-3):b2+3]))
print('words raw',len(R),'mine',len(M),'diffs',nd)
import glob,os
allr=''
for f in glob.glob(SP+'rashi_all/*.txt'):
    D=load(os.path.basename(f)[:-4]); allr+='\n'.join(dh+' '+tx for L in D.values() for dh,tx in L)
for dh,tx in rashi:
    if tx not in allr or dh not in allr: print('RASHI NOT VERBATIM:',dh,'|',tx[:60])
print('rashi notes',len(rashi))
for h in hg:
    print('HAGAHA (check by hand vs source):',h[:80])
