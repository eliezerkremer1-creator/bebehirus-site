# rchk.py rif.txt : for each Rashi note, list masechtos whose Rashi file contains dh and text verbatim
import re,sys,glob,os
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
cache='/home/claude/rif/shabbos/p3/print/rashi_plain.pkl'
import pickle
if os.path.exists(cache): R=pickle.load(open(cache,'rb'))
else:
  R={}
  for f in glob.glob(SP+'rashi_all/*.txt'):
    t=open(f,encoding='utf-8').read()
    t=re.sub(r'<[^>]+>',' ',t).replace("''",'"'); t=re.sub(r'\{[^}]*\}',' ',t)
    t=re.sub(r"\s+"," ",t).replace(" :",":").replace(" .",".")
    R[os.path.basename(f)[:-4]]=t
  pickle.dump(R,open(cache,'wb'))
def nz(s): return re.sub(r'\s+',' ',s.replace("''",'"')).replace(' :',':').replace(' .','.').strip()
sec=''
for n,ln in enumerate(open(sys.argv[1],encoding='utf-8'),1):
  m=re.search(r'גרסינן\s+(?:ב)?(\S+(?: \S+)?)',ln)
  for dh,tx in re.findall(r'<<(.+?)\|(.+?)>>',ln):
    tx2=nz(tx).rstrip(':').strip(); 
    hits=[k for k,v in R.items() if tx2[:60] in v and tx2[-40:] in v]
    full=[k for k in hits if tx2 in R[k]]
    flag='' if 'שבת' in full else '  <-- NOT SHABBOS'
    if not full: flag='  <-- NOT VERBATIM ANYWHERE'
    print(n,dh,'|',','.join(full) or ','.join(hits),flag)
