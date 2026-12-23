import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src=sys.argv[1]; out=sys.argv[2]
im=Image.open(src).convert('RGB')
W,H=im.size; mm=W/315.96
y0,y1,xa,xb=840,1730,2600,2730
# patch with clean spine texture from further down
ph=y1-y0
patch=im.crop((xa,1950,xb,1950+ph))
mask=Image.new('L',(xb-xa,ph),0)
ImageDraw.Draw(mask).rectangle((6,6,xb-xa-7,ph-7),fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(4))
im.paste(patch,(xa,y0),mask)
# render text RTL with raqm
f=ImageFont.truetype('/usr/share/fonts/truetype/culmus-fancy/TaameyFrankCLM-Bold.ttf',10,layout_engine=ImageFont.Layout.RAQM)
txt='אעלה את ירושלים'
target_len=1712-856
size=10
while True:
    f=ImageFont.truetype('/usr/share/fonts/truetype/culmus-fancy/TaameyFrankCLM-Bold.ttf',size,layout_engine=ImageFont.Layout.RAQM)
    b=f.getbbox(txt,direction='rtl')
    if b[2]-b[0]>=target_len: break
    size+=1
b=f.getbbox(txt,direction='rtl')
tw,th=b[2]-b[0],b[3]-b[1]
lay=Image.new('L',(tw+20,th+20),0)
ImageDraw.Draw(lay).text((10-b[0],10-b[1]),txt,font=f,fill=255,direction='rtl')
lay=lay.rotate(-90,expand=True)
col=Image.new('RGB',lay.size,(187,148,91))
cx=(2616+2714)//2; cy=(856+1712)//2
im.paste(col,(cx-lay.width//2,cy-lay.height//2),lay)
im.save(out,quality=95)
print(size,tw,th)
