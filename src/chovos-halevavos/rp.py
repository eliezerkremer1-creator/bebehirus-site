import sys,subprocess
from PIL import Image
f='/mnt/user-data/uploads/64510ac9-alhidjailfarida00yahugoog.pdf'
for ap in sys.argv[1:]:
    ap=int(ap); p=564-ap
    subprocess.run(['pdftoppm','-r','190','-f',str(p),'-l',str(p),'-gray','-png',f,'r'],check=True)
    im=Image.open(f'r-{p}.png'); bb=Image.eval(im,lambda v:255-v).point(lambda v:255 if v>100 else 0).getbbox()
    im=im.crop((max(bb[0]-10,0),max(bb[1]-10,0),bb[2]+10,bb[3]+10))
    # cut bottom google watermark region
    im=im.crop((0,0,im.width,im.height-70))
    im.save(f'a{ap:02d}.png'); print(ap,im.size)
