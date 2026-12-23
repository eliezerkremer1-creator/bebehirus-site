import sys
from PIL import Image
# usage: cr.py page y0 y1 out [x0 x1]
p,y0,y1,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
im=Image.open(f'/home/claude/rif/shabbos/p13/work/ocr/hi-{p}.png')
x0,x1=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (0,im.width)
c=im.crop((x0,y0,x1,y1)); 
if c.width>1200: c=c.resize((1200,int(c.height*1200/c.width)))
c.save(out)
