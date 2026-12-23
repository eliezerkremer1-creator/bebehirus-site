import fitz,sys,os
FRL='/home/claude/er/fonts/frl400.ttf'; DJV='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ff=fitz.Font(fontfile=FRL); fd=fitz.Font(fontfile=DJV)
SW={'(':')',')':'(','[':']',']':'['}
FIX=[('דרך ראש השנה','דרך רשות הרבים'),('מהרבי מאיר','מהר״ם'),('ואדוני אבי לדקדק','ואי אפשר לדקדק'),('ורבי אבי״ה','ור׳ אבי״ה'),('וראש חודש מחמירין','ורבינו חננאל מחמירין'),('וראש חודש ורב אלפס','ורבינו חננאל ורב אלפס'),('ואם אדוני אבי בי','ואם אי אפשר בי'),('אדוני אבי לנקותו','אי אפשר לנקותו'),('מבעל ידי','מבעוד יום'),('כבעל הלכות גדולות','כהאי גוונא'),('דכתו בחצר','דכחו בחצר')]
def patch(path,out,FIX=None,force=False):
    FIX=FIX or globals()['FIX']
    d=fitz.open(path); done=[]
    for p in d:
        todo=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                txt=''.join(s['text'] for s in l['spans'])
                for old,new in FIX:
                    if old in txt:
                        todo.append((l,txt,txt.replace(old,new),old))
        for l,txt,newtxt,old in todo:
            x0,y0,x1,y1=l['bbox']; size=l['spans'][0]['size']; base=l['spans'][0]['origin'][1]
            justified = force or (x0<76 and x1>515)
            p.add_redact_annot(fitz.Rect(x0-0.5,y0+0.3,x1+0.5,y1-0.3),fill=(1,1,1))
            p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
            lead=len(newtxt)-len(newtxt.lstrip(' ')); trail=len(newtxt)-len(newtxt.rstrip(' ')); words=newtxt.strip(' ').split(' ')
            spw=ff.text_length(' ',fontsize=size); x1-=lead*spw; x0+=trail*spw
            def segs(w):  # split into (font,text) runs: Hebrew/geresh -> FRL, . : -> DejaVu
                out=[];cur='';curf=None
                for ch in w:
                    f='d' if ch in '\'"().,:;[]-–' else 'f'
                    if f!=curf and cur: out.append((curf,cur));cur=''
                    curf=f;cur+=ch
                if cur: out.append((curf,cur))
                return out
            def wlen(w): return sum((fd if f=='d' else ff).text_length(t,fontsize=size) for f,t in segs(w))
            sp=ff.text_length(' ',fontsize=size)
            total=sum(wlen(w) for w in words)
            gap=sp
            if justified: gap=((x1-x0)-total)/(len(words)-1)
            x=x1
            tw=fitz.TextWriter(p.rect)
            for w in words:
                for f,t in segs(w):          # logical order, placed right-to-left
                    fnt=fd if f=='d' else ff
                    wd=fnt.text_length(t,fontsize=size)
                    x-=wd
                    tw.append((x,base),''.join(SW.get(c,c) for c in reversed(t)),font=fnt,fontsize=size)
                x-=gap
            tw.write_text(p,color=(0,0,0))
            done.append((p.number+1,old,round(gap/sp,2)))
    d.save(out,garbage=3,deflate=True)
    return done
if __name__=='__main__':
    print(patch(sys.argv[1],sys.argv[2]))
