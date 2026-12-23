import fitz,io,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
exec(open('content.py',encoding='utf-8').read())
src=open('content.py',encoding='utf-8').read()
d=fitz.open('bench-inyan.pdf')
F='/usr/share/fonts/truetype/culmus/FrankRuehlCLM-Bold.ttf'
def bottom(p):
    ys=[b[3] for b in p.get_text('blocks')]+[r['rect'].y1 for r in p.get_drawings() if r['rect'].height<800]
    return max(ys) if ys else 0
def fade(p,top,fn,bg,bias,txt):
    rect=fitz.Rect(0,top,595,842);W=2200;H=int(W*rect.height/rect.width)
    im=Image.open(fn).convert('RGB');iw,ih=im.size;ar=W/H
    if iw/ih>ar: nw=int(ih*ar);x0=(iw-nw)//2;im=im.crop((x0,0,x0+nw,ih))
    else: nh=int(iw/ar);y0=int((ih-nh)*bias);im=im.crop((0,y0,iw,y0+nh))
    im=im.resize((W,H),Image.LANCZOS)
    m=Image.new('L',(1,H));fz=int(H*0.42)
    for y in range(H):
        t=min(1,y/fz);m.putpixel((0,y),int(255*(t*t*(3-2*t))))
    m=m.resize((W,H))
    out=Image.new('RGB',(W,H),bg);out.paste(im,(0,0),m)
    assert txt in src,txt
    f=ImageFont.truetype(F,int(W*0.074),layout_engine=ImageFont.Layout.RAQM)
    tw=f.getlength(txt,direction='rtl');x=(W-tw)/2;y=int(H*0.80)
    sh=Image.new('L',(W,H),0);ImageDraw.Draw(sh).text((x,y),txt,font=f,fill=255,direction='rtl')
    sh=sh.filter(ImageFilter.GaussianBlur(26))
    out.paste((0,0,0),(0,0),sh.point(lambda v:min(255,int(v*1.5))))
    ImageDraw.Draw(out).text((x,y),txt,font=f,fill=(255,255,255),direction='rtl')
    b=io.BytesIO();out.save(b,'JPEG',quality=90);p.insert_image(rect,stream=b.getvalue())
PICS={5:('ph/123.jpg',.6,'אֶרֶץ חֶמְדָּה טוֹבָה וּרְחָבָה'),7:('ph/55.jpg',.8,'לְשָׂשׂוֹן וּלְשִׂמְחָה'),
      9:('ph/22.jpg',.9,'בְּרָכָה מְרֻבָּה בַּבַּיִת הַזֶּה'),11:('ph/326.jpg',.5,'לֶאֱכֹל מִפִּרְיָהּ וְלִשְׂבֹּעַ מִטּוּבָהּ')}
si=-1
for i,p in enumerate(d):
    if i<2: continue
    hasimg=bool(p.get_images())
    if hasimg: si+=1
    s=S[si];c=s['bg'];rgb=tuple(int(c[k:k+2],16) for k in (1,3,5))
    y=bottom(p) if not hasimg else 842
    p.draw_rect(p.rect,color=None,fill=tuple(v/255 for v in rgb),overlay=False)
    if hasimg or 842-y<200 or s['head'] not in PICS: continue
    fn,bias,txt=PICS[s['head']];fade(p,y+6,fn,rgb,bias,txt)
d.save('bench-tint.pdf',deflate=True);print(len(d))
