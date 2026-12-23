import fitz,sys,os,glob
sys.path.insert(0,'/home/claude/er')
import addhag as A
TAGDOC=fitz.open("/home/claude/er/z/מגילה/מהדורה רגילה/רי״ף מגילה – שלם.pdf")
def find(doc,key):
    for p in doc:
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if abs(s['size']-13.2)<0.2 and key in s['text']: return p.number
SPEC=dict(pagekey='רשאין לעקור רגליהם',linekey='שיגמור ש',Ytop=345,Yc=551.0,U=26.0,D=0,base0=534.5,
  body='"ויש מי שאומר שצריכין להמתין עד שיסיימו הצבור לענות אמן אחר ברכת שים שלום (וכן המנהג)"',ref='(שו"ע ורמ"א או"ח סימן קכ"ח סעיף ט"ז).')
def run(TAG):
    for ed in ['מהדורה רגילה','מהדורת כבוד']:
        for f in sorted(glob.glob(f'/home/claude/er/outM/מגילה/{ed}/*.pdf')):
            doc=fitz.open(f); r=A.apply(doc,dict(SPEC),TAG,find)
            if r: doc.save(f+'.tmp',garbage=4,deflate=True); doc.close(); os.replace(f+'.tmp',f)
            print(ed,os.path.basename(f),r)
