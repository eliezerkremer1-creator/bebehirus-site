import sys
from PIL import Image
n=sys.argv[1]; im=Image.open(f'p-{n}.png')
boxes=[tuple(map(int,a.split(','))) for a in sys.argv[2:]]
crops=[im.crop(b) for b in boxes]
s=3
W=max(c.width for c in crops)*s; H=sum(c.height*s+10 for c in crops)
out=Image.new('L',(W,H),255); y=0
for c in crops:
    c=c.convert('L').resize((c.width*s,c.height*s),Image.LANCZOS); out.paste(c,(0,y)); y+=c.height+10
out.save(f'work_{n}/zoom.png')
