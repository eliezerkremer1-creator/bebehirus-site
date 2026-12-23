import sys
from PIL import Image
n,x0,x1,y0,y1=[int(a) for a in sys.argv[1:6]]
s=float(sys.argv[6]) if len(sys.argv)>6 else 2
name=sys.argv[7] if len(sys.argv)>7 else 'c%d_%d_%d.png'%(n,x0,y0)
im=Image.open('/home/claude/shb/scan/p-%03d.png'%n).convert('L').crop((x0,y0,x1,y1))
im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
im.save(name); print(name,im.size)
