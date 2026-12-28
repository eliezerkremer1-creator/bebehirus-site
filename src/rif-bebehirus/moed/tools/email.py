# Replace the corrections e-mail on the dedication page and re-centre the line.
import fitz,sys,os,glob
H=os.path.dirname(os.path.abspath(__file__))
FR=fitz.Font(fontfile=H+'/fonts/frl400.ttf')
DJ=fitz.Font(fontfile=glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0])
NEW='bebehirus@gmail.com'; COL=(0x1a/255,0x2a/255,0x4a/255); SZ=10.5
def fix(doc):
    n=0
    for p in doc[:4] if len(doc)>4 else doc:
        t=p.get_text()
        if 'להערות ותיקונים' not in t or '@' not in t or NEW in t: continue
        sp=[s for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans'] if s['text'].strip()]
        he=next(s for s in sp if 'להערות' in s['text']); base=he['origin'][1]
        line=[s for s in sp if abs(s['origin'][1]-base)<3]
        x0=min(s['bbox'][0] for s in line); x1=max(s['bbox'][2] for s in line)
        p.add_redact_annot(fitz.Rect(x0-1,base-6,x1+1,base-2)); p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        h='להערות ותיקונים'[::-1]; wh=FR.text_length(h,SZ); wc=DJ.text_length(':',SZ); we=DJ.text_length(NEW,SZ); gap=4
        tot=wh+wc+gap+we; x=p.rect.width/2-tot/2; tw=fitz.TextWriter(p.rect)
        tw.append((x,base),NEW,font=DJ,fontsize=SZ); tw.append((x+we+gap,base),':',font=DJ,fontsize=SZ); tw.append((x+we+gap+wc,base),h,font=FR,fontsize=SZ)
        tw.write_text(p,color=COL); n+=1
    return n
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=fitz.open(f); n=fix(d)
        if n: d.save(f+'.tmp',garbage=3,deflate=True); d.close(); os.replace(f+'.tmp',f)
        print(n,f[-40:])
