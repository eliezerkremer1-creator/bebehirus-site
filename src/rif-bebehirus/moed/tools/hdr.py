# Header fix: "רי״ף · perek name · פרק N · masechta" spaced 30pt apart and centred, as in Shabbos.
import fitz,sys,os,glob
F=fitz.Font(fontfile=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts/frl700.ttf'))
MAS=['ראש השנה','מועד קטן','עירובין','פסחים','יומא','סוכה','ביצה','תענית','מגילה']
GAP=30.0; SZ=15.0
def parts(t):
    w=t.split()
    if not w or w[0]!='רי״ף': return None
    m=next((x for x in MAS if ' '.join(w).endswith(' '+x)),None)
    if not m: return None
    body=w[1:len(w)-len(m.split())]
    idx=[i for i,x in enumerate(body) if x=='פרק']
    if not idx: return None
    i=idx[-1]
    if i==0: return None
    return ['רי״ף',' '.join(body[:i]),' '.join(body[i:]),m]
def fix(doc):
    n=0;bad=[]
    for p in doc:
        sp=[s for b in p.get_text('dict',clip=fitz.Rect(30,20,565,66))['blocks'] for l in b.get('lines',[]) for s in l['spans'] if s['text'].strip().startswith('רי״ף') and abs(s['size']-15)<0.3 and 'Bold' in s['font']]
        if not sp: continue
        s=sp[0]; ps=parts(s['text'])
        if not ps: bad.append((p.number,s['text'])); continue
        ws=[F.text_length(x[::-1],SZ) for x in ps]; tot=sum(ws)+GAP*3
        if abs((s['bbox'][2]-s['bbox'][0])-tot)<1: continue
        base=s['origin'][1]; b=s['bbox']
        p.add_redact_annot(fitz.Rect(b[0]-1,base-7,b[2]+1,base-3))
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        x=p.rect.width/2+tot/2; tw=fitz.TextWriter(p.rect)
        for t,w in zip(ps,ws):
            tw.append((x-w,base),t[::-1],font=F,fontsize=SZ); x-=w+GAP
        tw.write_text(p,color=(0,0,0)); n+=1
    return n,bad
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=fitz.open(f); n,bad=fix(d)
        if n: d.save(f+'.tmp',garbage=3,deflate=True); d.close(); os.replace(f+'.tmp',f)
        print(n,len(bad),bad[:2],f[-45:])
