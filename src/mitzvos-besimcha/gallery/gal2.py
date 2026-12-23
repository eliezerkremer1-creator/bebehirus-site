import json,os,sys,glob
from PIL import Image,ImageDraw,ImageFont
from bidi.algorithm import get_display
D=os.path.expanduser('~/mnt/Downloads');m=json.load(open('final_map.json'));desc=json.load(open('desc.json'))
out=os.path.join(D,'גלריית מצוות בשמחה');os.makedirs(out,exist_ok=True)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=ImageFont.truetype(FB,28);F1=ImageFont.truetype(FB,17);F2=ImageFont.truetype(FR,15)
W,H=420,280;C,R=4,4;TH=95;pages=[];miss=[]
def find(k,v):
  vs=sorted(glob.glob(os.path.join(D,'q_'+k+'_v*.png')),key=os.path.getmtime)
  if v=='q_'+k and vs: return vs[-1]
  for n in [v,'q_'+k,'q_'+k+'_1','q_'+k+'_2']:
    p=os.path.join(D,n+'.png')
    if os.path.exists(p): return p
def wrap(t,f,w):
  ws=t.split();lines=[];cur=''
  for x in ws:
    s=(cur+' '+x).strip()
    if f.getlength(s)<=w: cur=s
    else: lines.append(cur);cur=x
  if cur: lines.append(cur)
  return lines
def rtl(d,xr,y,t,f,fill):
  s=get_display(t);d.text((xr-f.getlength(s),y),s,font=f,fill=fill)
for i in range(0,len(m),C*R):
  pg=Image.new('RGB',(C*W+(C+1)*12,60+R*(H+TH+14)),'white');d=ImageDraw.Draw(pg)
  ch=m[i:i+C*R];d.text((12,12),f'{ch[0][0]} – {ch[-1][0]}',fill='black',font=F)
  for j,(k,v) in enumerate(ch):
    x=12+(j%C)*(W+12);y=60+(j//C)*(H+TH+14)
    p=find(k,v)
    if p:
      im=Image.open(p).convert('RGB');im.thumbnail((W,H));pg.paste(im,(x+(W-im.width)//2,y))
    else: miss.append(k);d.rectangle((x,y,x+W,y+H),outline='red')
    d.text((x+2,y+H+4),k,fill='darkred',font=F)
    t1,t2=desc.get(k,['',''])
    l1=wrap(t1,F1,W-80)[:2];yy=y+H+4
    for l in l1: rtl(d,x+W,yy,l,F1,'black');yy+=21
    for l in wrap(t2,F2,W)[:3-len(l1)+1]: rtl(d,x+W,yy,l,F2,(70,70,70));yy+=18
  pages.append(pg)
pages[0].save(os.path.join(out,'כל התמונות.pdf'),save_all=True,append_images=pages[1:],resolution=100)
pages[3].save(os.path.join(D,'_gal','prev.jpg'),quality=70)
print(len(pages),'pages; missing',miss)
