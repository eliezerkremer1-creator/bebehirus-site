import json,os
from PIL import Image,ImageDraw,ImageFont
D=json.load(open("alt.json",encoding="utf-8"));ev=D["ev"];END=D["end"];secs={int(k):v for k,v in D["secs"].items()}
L=ImageFont.Layout.RAQM
fBig=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerifHebrew-Bold.ttf",96,layout_engine=L)
fHead=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerifHebrew-Bold.ttf",56,layout_engine=L)
fSec=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansHebrew-Regular.ttf",42,layout_engine=L)
fTitle=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerifHebrew-Bold.ttf",150,layout_engine=L)
W,H=1920,1080;BG=(18,24,36);WHITE=(240,240,245);DIM=(110,125,145);GOLD=(250,200,80);ACC=(140,180,230)
E1=60/63/2;E2=60/56/2;TB=(END+2)*8
def sec(p): return p*E1 if p<=TB else TB*E1+(p-TB)*E2
TOTAL=211.0
for e in ev: e["t"]=sec(e["pos"]);e["te"]=sec(e["pos"]+e["d"])
lyr=[e for e in ev if e.get("sy")]
lines=[[]]
for e in lyr:
    lines[-1].append(e)
    if e["s"] in("יךָ","נִּי") : lines.append([])
lines=[l for l in lines if l]
for i,l in enumerate(lines):
    for e in l: e["line"]=i
INAME={"cl":"עכשיו מנגן הקלרינט","vn":"עכשיו מנגן הכינור"}
import re
def fix(t):
    out=[];base=None;marks=[]
    def flush():
        if base is None: return
        first=[m for m in marks if m in "\u05bc\u05c1\u05c2"];rest=[m for m in marks if m not in first]
        out.append(base+"".join(first)+"".join(rest))
    for c in t:
        if "\u0591"<=c<="\u05c7" and c not in "\u05be\u05c0\u05c3\u05c6": marks.append(c)
        else:
            flush();base=c;marks=[]
    flush();return "".join(out)
def words(line):
    ws=[[]]
    for e in line:
        ws[-1].append(e)
        if e["sy"] in("end","single"): ws.append([])
    return [w for w in ws if w]
def draw_line(d,line,y,cur,font,base):
    gap=font.getlength(" ")*1.2
    ws=words(line);sw=[[font.getlength(fix(s["s"]),direction="rtl") for s in w] for w in ws]
    tot=sum(sum(x) for x in sw)+gap*(len(ws)-1);x=W/2+tot/2
    for w,ww in zip(ws,sw):
        for s,wd in zip(w,ww):
            col=base
            if cur is not None:
                if s is cur: col=GOLD
                elif s["t"]<cur["t"]: col=WHITE
            d.text((x,y),fix(s["s"]),font=font,fill=col,anchor="rm",direction="rtl");x-=wd
        x-=gap
def frame(t,fn):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    d.text((W-80,90),fix("אַל תַּשְׁלִיכֵנִי"),font=fHead,fill=ACC,anchor="rm",direction="rtl")
    s=[v for b,v in sorted(secs.items()) if b*8<= (t/E1 if t<=TB*E1 else TB+(t-TB*E1)/E2)+0.01]
    d.text((80,90),s[-1] if s else "",font=fSec,fill=DIM,anchor="lm",direction="rtl")
    first=lyr[0]["t"]-4*E1
    if t<first:
        d.text((W/2,H/2-60),fix("אַל תַּשְׁלִיכֵנִי"),font=fTitle,fill=WHITE,anchor="mm",direction="rtl")
        d.text((W/2,H/2+90),"תהלים נא, יג · ניגון מקורי",font=fSec,fill=DIM,anchor="mm",direction="rtl")
    else:
        cur=None
        for e in lyr:
            if e["t"]<=t+1e-6: cur=e
        if cur and t>cur["te"]+2*E1: 
            nxt=[e for e in lyr if e["t"]>t]
            li=nxt[0]["line"] if nxt else cur["line"];hl=None
            if not nxt: li=None
        else:
            li=cur["line"] if cur else 0;hl=cur
        if li is not None:
            draw_line(d,lines[li],H/2-70,hl if hl and hl["line"]==li else None,fBig,DIM if not(hl and hl["line"]==li) else DIM)
            if li+1<len(lines): draw_line(d,lines[li+1],H/2+110,None,fBig,(60,72,90))
        tt=t
        k=[e for e in ev if e["p"] is not None and e["t"]<=tt+1e-6]
        if k and tt<TOTAL-6: d.text((W/2,H-90),INAME[k[-1]["inst"]],font=fSec,fill=ACC,anchor="mm",direction="rtl")
    d.text((W/2,H-30),"(תהלים נא, יג)",font=fSec,fill=(70,80,100),anchor="mm",direction="rtl") if False else None
    im.save(fn,quality=90)
os.makedirs("fra",exist_ok=True)
times=sorted(set([0.0]+[e["t"] for e in lyr]+[e["te"]+2*E1 for e in lyr]+[lyr[0]["t"]-4*E1]+[e["t"] for e in ev if e["p"] is not None and e["s"]=="~" and e["pos"]%8==0]+[sec(b*8) for b in secs]))
times=[x for x in times if 0<=x<TOTAL]
with open("fra/list.txt","w") as f:
    for i,t in enumerate(times):
        frame(t+0.001,f"fra/{i:04d}.jpg");f.write(f"file '{i:04d}.jpg'\nduration {(times[i+1] if i+1<len(times) else TOTAL)-t:.4f}\n")
    f.write(f"file '{len(times)-1:04d}.jpg'\n")
frame(lyr[3]["t"]+0.01,"a1.jpg");frame(lyr[30]["t"]+0.01,"a2.jpg");print(len(times))
