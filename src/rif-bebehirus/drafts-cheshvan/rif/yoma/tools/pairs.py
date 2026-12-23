import sys,glob
from PIL import Image
d=sys.argv[1]; fs=sorted(glob.glob(d+'/a-*.png'))
for i in range(0,len(fs),2):
    ims=[Image.open(f) for f in fs[i:i+2]]
    w=sum(im.width for im in ims); h=max(im.height for im in ims)
    out=Image.new('RGB',(w,h),'white'); x=0
    for im in reversed(ims): out.paste(im,(x,0)); x+=im.width
    out.save(f'{d}/pair{i//2+1:02d}.png')
print(len(fs))
