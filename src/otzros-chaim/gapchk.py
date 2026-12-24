# lists pages of a PDF that have a large blank band in the middle (layout check)
import sys,subprocess,glob,os,shutil
from PIL import Image
import numpy as np
pdf=sys.argv[1]; d='/tmp/gap'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
subprocess.run(['pdftoppm','-r','30','-gray','-png',pdf,d+'/p'],check=True)
bad=[]
for n,f in enumerate(sorted(glob.glob(d+'/p-*.png')),1):
    a=np.array(Image.open(f).convert('L'))<160; rows=a.any(axis=1); h=len(rows)
    ys=[i for i in range(h) if rows[i]]
    if not ys: continue
    g=max((b-a_ for a_,b in zip(ys,ys[1:])),default=0)
    # ignore gap before page number at bottom: find largest gap whose lower edge is above 93% height
    gs=[(b-a_,a_) for a_,b in zip(ys,ys[1:]) if b<h*0.93]
    g,pos=max(gs) if gs else (0,0)
    if g>h*0.14: bad.append((n,round(g/h,2)))
print(len(bad),bad)
