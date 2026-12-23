import sys
from PIL import Image
n,x0,x1,y0,y1,h=[int(a) for a in sys.argv[1:7]]
s=float(sys.argv[7]); pre=sys.argv[8]
im=Image.open('/home/claude/shb/scan/p-%03d.png'%n).convert('L')
k=0; y=y0
while y<y1-20:
    c=im.crop((x0,y,x1,min(y+h,y1)))
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    c.save('%s_%02d.png'%(pre,k)); print('%s_%02d.png'%(pre,k),y,c.size); k+=1; y+=h-35
