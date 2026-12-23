import fitz,sys,os,glob
sys.path.insert(0,'/home/claude/er')
import patch as P
OUT='/home/claude/er/outM/'
for m in ["מועד קטן"]:
    for ed in ['מהדורה רגילה','מהדורת כבוד']:
        os.makedirs(OUT+m+'/'+ed,exist_ok=True)
        for f in sorted(glob.glob(f'/home/claude/er/z/{m}/{ed}/*.pdf')):
            print(m,ed,os.path.basename(f),P.patch(f,OUT+m+'/'+ed+'/'+os.path.basename(f)))
