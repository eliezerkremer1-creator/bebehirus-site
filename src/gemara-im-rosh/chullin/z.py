import sys
from PIL import Image
# z.py n col y0 y1 [x0 x1]  (page coords; col R/L sets default x range)
n,c,y0,y1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
im=Image.open(f'/home/claude/myt/p-{n}.png');W=im.width
x0,x1=(W//2-25,W) if c=='R' else (0,W//2+25)
if len(sys.argv)>5: x0,x1=int(sys.argv[5]),int(sys.argv[6])
t=im.crop((x0,y0,x1,y1)); t=t.resize((t.width*2,t.height*2),Image.LANCZOS)
out=f'/home/claude/myt/work_{n}/z_{c}_{y0}.png'; t.save(out); print(out,t.size)
