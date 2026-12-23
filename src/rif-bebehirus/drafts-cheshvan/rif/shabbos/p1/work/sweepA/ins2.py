import re,sys
sys.path.insert(0,'/home/claude/rif/shabbos/p1/work/sweepA')
from salib import seif
def norm(s): return re.sub(r'\s+',' ',s)
R='/home/claude/rif/shabbos/'
J=[
('p1/rif1.txt',742,'רנב:ה','ויש אוסרים ברחיים','ס"ס רמ"ד.','רמ"א או"ח סימן רנ"ב סעיף ה\' (ובסתם פסק השו"ע כרי"ף).'),
('p1/rif1.txt',1065,'רנה:ג','וכן מדורה של קנים','ויש אומרים בהיפך','שו"ע או"ח סימן רנ"ה סעיף ג\' (ובסתם פסק כרי"ף).'),
('p2/rif2.txt',191,'תרעה:ג','אבל אם הדליקה חרש','מותר','שו"ע או"ח סימן תרע"ה סעיף ג\' (ובסתם פסק כרי"ף).'),
('p3/rif3.txt',282,'שיח:ט','ויש אוסרים לתת מלח','(תוס\' ומרדכי פרק כירה)','רמ"א או"ח סימן שי"ח סעיף ט\'.'),
('p6/rif6.txt',344,'שלד:יד','הקמיעין','ויש אומרים שמצילין','שו"ע או"ח סימן של"ד סעיף י"ד (ובסתם פסק כרי"ף).'),
]
out={}
for f,ln,k,a,b,m in J:
    t=norm(seif('sa_oc.txt',k)); i=t.find(a); j=t.find(b,i); assert i>=0 and j>=0,(k,a,b)
    s=t[i:j+len(b)].strip().rstrip(':')
    out.setdefault(f,[]).append((ln,'%'+s+'|'+m)); print(f,ln,'%'+s+'|'+m)
if len(sys.argv)>1:
  for f,L in out.items():
    lines=open(R+f).read().split('\n')
    for ln,h in sorted(L,reverse=True): lines.insert(ln,h)
    open(R+f,'w').write('\n'.join(lines))
