import json,os,sys
from PIL import Image,ImageDraw,ImageFont
D=os.path.expanduser('~/mnt/Downloads');m=json.load(open(sys.argv[1]))
out=os.path.join(D,'גלריית מצוות בשמחה');os.makedirs(out,exist_ok=True)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
except: F=ImageFont.load_default()
W,H=420,280;C,R=4,5;miss=[];pages=[]
def find(k,v):
  for n in [v,'q_'+k,'q_'+k+'_1','q_'+k+'_2']:
    p=os.path.join(D,n+'.png')
    if os.path.exists(p): return p
for i in range(0,len(m),C*R):
  pg=Image.new('RGB',(C*W+(C+1)*10,R*(H+40)+(R+1)*10+50),'white');d=ImageDraw.Draw(pg)
  chunk=m[i:i+C*R];d.text((10,10),f'{chunk[0][0]} – {chunk[-1][0]}',fill='black',font=F)
  for j,(k,v) in enumerate(chunk):
    x=10+(j%C)*(W+10);y=60+(j//C)*(H+50)
    p=find(k,v)
    if p:
      im=Image.open(p).convert('RGB');im.thumbnail((W,H));pg.paste(im,(x+(W-im.width)//2,y))
    else: miss.append(k);d.rectangle((x,y,x+W,y+H),outline='red')
    d.text((x+5,y+H+5),k,fill='darkred',font=F)
  pages.append(pg)
pages[0].save(os.path.join(out,'כל התמונות.pdf'),save_all=True,append_images=pages[1:],resolution=100)
print(len(pages),'pages; missing',len(miss),miss[:40])
