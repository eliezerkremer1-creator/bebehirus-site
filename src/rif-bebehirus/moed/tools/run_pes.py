import fitz,sys,os,glob
sys.path.insert(0,'/home/claude/er')
import addhag as A, patch as P
TAGDOC=fitz.open("/home/claude/er/z/פסחים/מהדורה רגילה/רי״ף פסחים – שלם.pdf")
TAG=(TAGDOC,31,fitz.Rect(484.2,566.6,517.8,578.0),574.8)
def find(doc,key):
    for p in doc:
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if abs(s['size']-13.2)<0.2 and key in s['text']: return p.number
SPEC=dict(pagekey='כגון כותח הבבלי',linekey='כגון כותח הבבלי',Ytop=366,Yc=561,U=7.5,D=5.5,base0=565.65,
  body='"תערובת חמץ עוברים עליו משום בל יראה ובל ימצא כגון המורייס וכותח הבבלי"',ref='(שו"ע או"ח סי\' תמ"ב סעי\' א\').')
OUT='/home/claude/er/outP/'
for ed in ['מהדורה רגילה','מהדורת כבוד']:
    os.makedirs(OUT+ed,exist_ok=True)
    for f in sorted(glob.glob(f'/home/claude/er/z/פסחים/{ed}/*.pdf')):
        tmp='/tmp/_p.pdf'; d1=P.patch(f,tmp)
        doc=fitz.open(tmp); r=A.apply(doc,dict(SPEC),TAG,find)
        doc.save(OUT+ed+'/'+os.path.basename(f),garbage=4,deflate=True)
        print(ed,os.path.basename(f),len(doc),d1,r)
