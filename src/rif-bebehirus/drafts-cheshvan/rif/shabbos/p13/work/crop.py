import sys,json
sys.path.insert(0,'/home/claude/rif/shabbos/p13/work')
from ext import lines
from PIL import Image,ImageDraw
# usage: crop.py flags.json outprefix [ids...]
FL=json.load(open(sys.argv[1])); pre=sys.argv[2]
ids=[int(x) for x in sys.argv[3:]] or list(range(1,len(FL)+1))
D='/home/claude/rif/shabbos/p13/work/ocr'
rng={}
def xr(p):
    if p not in rng:
        g=[l for l in lines(p) if l['y0']>230 and l['conf']>=75 and l['h']>=36 and (l['x1']-l['x0'])>=500]
        rng[p]=(sorted(l['x0'] for l in g)[len(g)//2]-30, sorted(l['x1'] for l in g)[len(g)//2]+30) if g else (60,1640)
    return rng[p]
strips=[]
for i in ids:
    p,y=FL[i-1]; x0,x1=xr(p)
    im=Image.open(f'{D}/hi-{p}.png').convert('L')
    c=im.crop((x0,max(0,y-12),x1,y+120))
    W=1100; c=c.resize((W,int(c.height*W/c.width)))
    lab=Image.new('L',(W+70,c.height),255); lab.paste(c,(70,0))
    ImageDraw.Draw(lab).text((5,10),str(i),fill=0)
    ImageDraw.Draw(lab).line((0,0,W+70,0),fill=0,width=3)
    strips.append(lab)
k=0
for s0 in range(0,len(strips),7):
    ch=strips[s0:s0+7]; H=sum(s.height for s in ch)
    out=Image.new('L',(ch[0].width,H),255); y=0
    for s in ch: out.paste(s,(0,y)); y+=s.height
    out=out.resize((out.width*2//3,out.height*2//3))
    # big label numbers
    out.save(f'{pre}{k}.png'); print(f'{pre}{k}.png',ids[s0:s0+7]); k+=1
