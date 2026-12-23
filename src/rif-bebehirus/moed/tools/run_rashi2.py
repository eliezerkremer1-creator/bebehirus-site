import sys,fitz,glob,os
sys.path.insert(0,'/home/claude/er'); import addrashi as A
J={'עירובין':[[('שעשאה מן הצד','הצד','מן הצד','שמתח הזמורה מזה לזה באמצעיתו ולא על ראשיהן:')]],
   'פסחים':[[('יבדוק בתוך המועד','המועד','בתוך המועד','בשעה ששית שהוא מועד הביעור:'),('=המועד','המועד','לאחר המועד','משש שעות ולמעלה עד שתחשך:')]]}
for m,groups in J.items():
    for ed in ['מהדורה רגילה','מהדורת כבוד']:
        for f in sorted(glob.glob(f'outR/{m}/{ed}/*.pdf')):
            d=fitz.open(f); res=[]
            for g in groups:
                try: res.append(A.add(d,g,verbose=(ed=='מהדורה רגילה' and 'שלם' in f)))
                except AssertionError as e: res.append(('FAIL',str(e)[:80]))
            if any(r and r[0]!='FAIL' for r in res): d.save(f+'.tmp',garbage=4,deflate=True); d.close(); os.replace(f+'.tmp',f)
            print(m,ed[-5:],os.path.basename(f)[-11:],res)
