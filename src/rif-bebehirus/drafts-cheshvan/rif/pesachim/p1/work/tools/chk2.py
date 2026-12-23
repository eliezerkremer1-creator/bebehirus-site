# usage: chk2.py rif.txt raw.txt
import re,sys,difflib,glob
sys.path.insert(0,'/home/claude/rif/pesachim/p1/work/tools')
import sx, rsx
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
mine=open(sys.argv[1],encoding='utf-8').read()
raw=open(sys.argv[2],encoding='utf-8').read()
def norm(t):
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r'[.,:;?!"\'()\[\]\-–—]',' ',t)
    return t.split()
r=re.sub(r'<h2>.*?</h2>','',raw)
r=re.sub(r"<b><big>(.*?)</big></b>",r'\1',r)
r=re.sub(r"(^|\n)(מתני'|גמ')",r'\1 ',r)
r=re.sub(r'<b>(סליקו|סלקא|סליקא) להו[^<]*</b>',' ',r)
r=re.sub(r'<i data-commentator[^>]*></i>','',r); r=re.sub(r'<sup[^>]*>.*?</sup>','',r)
r=re.sub(r'<[^>]+>','',r)
r=re.sub(r'\((?:דף|שם|מכלתין|ע"ז|ברכות|יבמות|מ"ק|פסחים)[^)]*\)',' ',r)
r=re.sub(r'\([א-ת]+(?: [אב])? [א-ת״׳"\']+(?:[:,][א-ת״׳"\'\-]+)?\)',' ',r)
R=norm(r)
lines=[];rashi=[];hg=[]
for ln in mine.split('\n'):
    if ln.startswith('@') or ln.startswith('#'): continue
    if ln.startswith('%'): hg.append(ln[1:]); continue
    for m in re.finditer(r'<<(.+?)\|(.+?)>>',ln): rashi.append((m.group(1),m.group(2)))
    ln=re.sub(r'<<.+?>>','',ln); ln=re.sub(r'\^\^.*$','',ln)
    ln=re.sub(r'\{[^}]*\}',' ',ln); ln=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r' \1 ',ln)
    lines.append(ln.replace('**',''))
M=norm(' '.join(lines))
sm=difflib.SequenceMatcher(None,R,M,autojunk=False); nd=0
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op!='equal':
        nd+=1; print('DIFF',op,'RAW:',' '.join(R[max(0,a1-3):a2+3]),'| MINE:',' '.join(M[max(0,b1-3):b2+3]))
print('words raw',len(R),'mine',len(M),'diffs',nd)
allr=''
for f in glob.glob(SP+'rashi_all/*.txt'):
    D=rsx.load(f.split('/')[-1][:-4]); allr+='\n'.join(dh+' \x01'+tx for L in D.values() for dh,tx in L)+'\n'
for dh,tx in rashi:
    if (dh+' \x01'+tx) not in allr: print('RASHI NOT VERBATIM:',dh,'|',tx[:60])
print('rashi notes',len(rashi))
src=''
for c in ['oc','yd','eh','cm']: src+='\n'.join(sx.load(c).values())
for f in glob.glob(SP+'rmb_all/*.txt'):
    t=re.sub(r'[֑-ׇ]','',open(f,encoding='utf-8').read()); src+=re.sub(r'<[^>]+>','',t)
for h in hg:
    tx=h.split('|')[0]
    print('HAGAHA', 'OK' if tx in src else 'NOT VERBATIM', tx[:60])
