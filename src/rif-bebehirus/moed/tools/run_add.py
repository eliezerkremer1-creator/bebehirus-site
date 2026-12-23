import fitz,sys,os
sys.path.insert(0,'/home/claude/er')
import addhag as A
from specs import SPECS
TAGDOC=fitz.open("/home/claude/er/z/עירובין/מהדורה רגילה/רי״ף עירובין – שלם.pdf")
TAG=(TAGDOC,13,fitz.Rect(476.9,709.6,515.6,719.6),717.1)
def find(doc,key):
    for p in doc:
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if abs(s['size']-13.2)<0.2 and key in s['text']: return p.number
A.find_page=find
def run(src,out):
    doc=fitz.open(src); res=[]
    for sp in SPECS:
        r=A.apply(doc,sp,TAG)
        res.append((sp['id'],r))
    doc.save(out,garbage=4,deflate=True)
    return res
if __name__=='__main__': print(run(sys.argv[1],sys.argv[2]))
