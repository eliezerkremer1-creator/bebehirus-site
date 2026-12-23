import sys
from PIL import Image
ks=sys.argv[1:]
W=640;H=427
c=Image.new('RGB',(W*min(2,len(ks)),H*((len(ks)+1)//2)),'white')
for i,k in enumerate(ks):
    im=Image.open(f'/mnt/user-data/uploads/Downloads/q_{k}.png').convert('RGB').resize((W,H))
    c.paste(im,((i%2)*W,(i//2)*H))
c.save('pair.jpg',quality=85)
