import sys, pymupdf as f
from PIL import Image
pages=[int(x) for x in sys.argv[2].split(',')]
d=f.open(sys.argv[1]); ims=[]
for p in pages:
    pix=d[p-1].get_pixmap(dpi=int(sys.argv[4]) if len(sys.argv)>4 else 55); fn=f'/tmp/s{p}.png'; pix.save(fn); ims.append(Image.open(fn))
w,h=ims[0].size; n=len(ims); cols=min(n,3); rows=(n+cols-1)//cols
s=Image.new('RGB',(w*cols+10*(cols-1),h*rows+10*(rows-1)),'#777')
for i,im in enumerate(ims): s.paste(im,((cols-1-i%cols)*(w+10),(i//cols)*(h+10)))
s.save(sys.argv[3])
