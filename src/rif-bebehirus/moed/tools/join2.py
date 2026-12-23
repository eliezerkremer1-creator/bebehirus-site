import fitz,sys,os
F7=fitz.Font(fontfile='/home/claude/er/fonts/frl700.ttf'); D4=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'); D7=fitz.Font(fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
M=[("עירובין","out2/רי״ף עירובין – להדפסה"),("פסחים","outP"),("ראש השנה","outM/ראש השנה"),("יומא","z/יומא"),("סוכה","outM/סוכה"),("ביצה","outM/ביצה"),("תענית","z/תענית"),("מגילה","outM/מגילה"),("מועד קטן","outM/מועד קטן")]
def path(m,base,ed): return f"{base}/{ed}/רי״ף {m} – שלם.pdf"
def line(page,W,y,words,size,col):
    # words drawn RTL separated by middle dots
    sep=' · '; ws=[F7.text_length(w,fontsize=size) for w in words]; sw=D7.text_length(sep,fontsize=size*0.8)
    tot=sum(ws)+sw*(len(words)-1); x=W/2+tot/2
    tw=fitz.TextWriter(page.rect)
    for i,w in enumerate(words):
        x-=ws[i]; tw.append((x,y),w[::-1],font=F7,fontsize=size)
        if i<len(words)-1: x-=sw; tw.append((x,y-size*0.05),sep,font=D7,fontsize=size*0.8)
    tw.write_text(page,color=col); return tot
def build(ed,out):
    o=fitz.open(); toc=[]; n=0   # n = printed page counter (pdf index - 2)
    first=fitz.open(path(*M[0],ed)); W,H=first[0].rect.width,first[0].rect.height
    o.insert_pdf(first,from_page=0,to_page=1)
    info=[]
    for k,(m,base) in enumerate(M):
        src=fitz.open(path(m,base,ed)); nb=len(src)-4
        if k>0:
            div=fitz.open(path(m,base,'מהדורה רגילה')); o.insert_pdf(div,from_page=0,to_page=0); o.new_page(-1,width=W,height=H)
        start=len(o); assert start%2==0,(m,start)
        o.insert_pdf(src,from_page=2,to_page=len(src)-3)
        for i in range(nb):
            pg=o[start+i]; s=str(start+i-1)
            if k>0:
                pg.draw_rect(fitz.Rect(253,803,343,825),color=None,fill=(1,1,1))
                w=D4.text_length(s,fontsize=10); tw=fitz.TextWriter(pg.rect); tw.append((W/2-w/2,817.3),s,font=D4,fontsize=10); tw.write_text(pg,color=(0,0,0))
        toc.append([1,'מסכת '+m,start+1]); info.append((m,start-1,start+nb-2))
    if len(o)%2==0: o.new_page(-1,width=W,height=H)
    o.insert_pdf(first,from_page=len(first)-1,to_page=len(first)-1)
    c=o[0]
    c.add_redact_annot(fitz.Rect(120,428,475,476),fill=None); c.apply_redactions(images=0,graphics=0)
    col=(0x1a/255,0x2a/255,0x4a/255)
    a=line(c,W,447,['עירובין','פסחים','ראש השנה','יומא','סוכה'],19,col)
    b=line(c,W,471,['ביצה','תענית','מגילה','מועד קטן'],19,col)
    o.set_toc(toc)
    o.save(out,garbage=4,deflate=True)
    return len(o),info,round(a),round(b)
os.makedirs('out4',exist_ok=True)
for ed in ('מהדורה רגילה','מהדורת כבוד'):
    print(ed,build(ed,f'out4/רי״ף סדר מועד (עירובין – מועד קטן) – {ed}.pdf'))
