import sys
from PIL import Image
p=int(sys.argv[1]); y0=int(sys.argv[2]); y1=int(sys.argv[3])
im=Image.open(f'pg-{p:02d}.png'); W,H=im.size
x1=int(0.83*W); mid=x1//2
ims=[]
for (a,b) in [(mid-70,x1),(0,mid+70)]:
    s=im.crop((a,y0,b,y1)); s=s.resize((int(s.width*1.7),int(s.height*1.7)),Image.LANCZOS); ims.append(s)
# stack right half above left half
out=Image.new('L',(ims[0].width,ims[0].height+ims[1].height+10),255)
out.paste(ims[0],(0,0)); out.paste(ims[1],(0,ims[0].height+10)); out.save('b.png'); print(out.size)
