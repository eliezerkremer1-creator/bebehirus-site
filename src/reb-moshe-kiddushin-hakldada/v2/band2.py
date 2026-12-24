import sys
from PIL import Image
p=int(sys.argv[1]); y0=int(sys.argv[2]); y1=int(sys.argv[3])
im=Image.open(f'r-{p:03d}.png')
x1=1380; mid=x1//2; S=float(sys.argv[4]) if len(sys.argv)>4 else 1.75
ims=[]
for (a,b) in [(mid-60,x1),(0,mid+60)]:
    s=im.crop((a,y0,b,y1)); s=s.resize((int(s.width*S),int(s.height*S)),Image.LANCZOS); ims.append(s)
out=Image.new('L',(ims[0].width,ims[0].height*2+10),255)
out.paste(ims[0],(0,0)); out.paste(ims[1],(0,ims[0].height+10)); out.save('b.png'); print(out.size)
