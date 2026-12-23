import sys
from PIL import Image, ImageDraw
n=int(sys.argv[1]); x0,y0,x1,y1=map(int,sys.argv[2:6]); s=float(sys.argv[6])
im=Image.open('p-0%d.png'%n).convert('RGB').crop((x0,y0,x1,y1))
d=ImageDraw.Draw(im)
for x in range((x0//200+1)*200,x1,200):
    d.line([(x-x0,0),(x-x0,im.height)],fill=(255,0,0),width=2); d.text((x-x0+4,4),str(x),fill=(255,0,0))
for y in range((y0//200+1)*200,y1,200):
    d.line([(0,y-y0),(im.width,y-y0)],fill=(0,0,255),width=2); d.text((4,y-y0+4),str(y),fill=(0,0,255))
im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); im.save('rwork_%d/grid.png'%n)
