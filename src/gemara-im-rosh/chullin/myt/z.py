import sys
from PIL import Image
n=int(sys.argv[1]); x0,y0,x1,y1=map(int,sys.argv[2:6]); out=sys.argv[6]
im=Image.open(f'p-{n}.png').crop((x0,y0,x1,y1)); im=im.resize((im.width*2,im.height*2),Image.LANCZOS); im.save(f'work_{n}/{out}.png')
