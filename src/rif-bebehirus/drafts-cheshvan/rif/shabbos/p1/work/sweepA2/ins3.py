import re,sys
sys.path.insert(0,'/home/claude/rif/shabbos/p1/work/sweepA')
from salib import seif
def norm(s): return re.sub(r'\s+',' ',s)
R='/home/claude/rif/shabbos/'
# (file, anchor substring of Rif line, sa key, start, end, mareh)
J=[
('p1/rif1.txt','הכא - אתעבידא מחשבתו.^^','שמח:א','ויש אומרים דהני מילי','ויבא לידי חיוב חטאת','שו"ע או"ח סימן שמ"ח סעיף א\' (ובסתם פסק כרי"ף).'),
('p1/rif1.txt','וברביעי ובחמישי מותר).^^','רמו:א','מותר להשאיל ולהשכיר','על שביתת כלים','שו"ע או"ח סימן רמ"ו סעיף א\' (והרמ"א שם פסק כי"א, כרי"ף).'),
('p2/rif2.txt','גזירה שמא ירתיח.^^','רנז:א','ויש אומרים דכל זה אינו אסור','שלא יהא רגיל לעשות כן','רמ"א או"ח סימן רנ"ז סעיף א\'.'),
('p4/rif4.txt','שהלכה כרבי יוסי.^^','שח:כה','וי"א דוקא עורות','[רש"י פרק במה טומנין]','רמ"א או"ח סימן ש"ח סעיף כ"ה.'),
]
out={}
for f,anc,k,a,b,m in J:
    t=norm(seif('sa_oc.txt',k)); i=t.find(a); j=t.find(b,i); assert i>=0 and j>=0,(k,a,b)
    s=t[i:j+len(b)].strip().rstrip(':')
    h='%'+s+'|'+m
    L=open(R+f).read().split('\n')
    idx=[n for n,l in enumerate(L) if anc in l]; assert len(idx)==1,(f,anc,idx)
    n=idx[0]
    assert not L[n+1].startswith('%'), ('already hagaha after',f,L[n+1][:80])
    print(f,n+1,h,'\n')
    if len(sys.argv)>1:
        L.insert(n+1,h); open(R+f,'w').write('\n'.join(L))
