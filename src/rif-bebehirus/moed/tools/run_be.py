import sys,glob,os
sys.path.insert(0,'/home/claude/er'); import patch as P
for ed in ['מהדורה רגילה','מהדורת כבוד']:
    for f in sorted(glob.glob(f'/home/claude/er/outM/ביצה/{ed}/*.pdf')):
        r=P.patch(f,f+'.tmp',FIX=[('ואשתו פסקון רב','ואשתו פסק רב'),('לילך ולוא אסרינן','לילך ולא אסרינן')],force=True); os.replace(f+'.tmp',f); print(os.path.basename(f),r)
