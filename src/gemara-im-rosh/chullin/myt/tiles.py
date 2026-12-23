import sys
from PIL import Image
n=int(sys.argv[1]); a=int(sys.argv[2]); b=int(sys.argv[3]); g=int(sys.argv[4]); h=int(sys.argv[5]) if len(sys.argv)>5 else 380
im=Image.open(f'p-{n}.png')
for name,(x0,x1) in {'R':(g-15,im.width),'L':(0,g+15)}.items():
    y=a;i=0
    while y<b:
        y1=min(b,y+h)
        im.crop((x0,y,x1,y1)).save(f'work_{n}/{name}{i}.png'); print(name,i,y,y1)
        if y1>=b: break
        y=y1-70;i+=1
