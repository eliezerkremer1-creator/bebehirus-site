# חוברת מימין לשמאל: שני עמודים על צד A4 לרוחב, הצד האחורי הפוך (דו-צדדי, היפוך בצד הארוך)
import sys
from pypdf import PdfReader,PdfWriter,Transformation,PageObject
src,out=sys.argv[1:3]
r=PdfReader(src);n=len(r.pages);N=(n+3)//4*4
W,H=841.89,595.276
w=PdfWriter()
pos=list(range(1,n))+[None]*(N-n)+[n]   # עמוד ריק, אם צריך, לפני הכריכה האחורית
def put(pg,no,x):
    if no is None: return
    p=r.pages[no-1];s=min(W/2/float(p.mediabox.width),H/float(p.mediabox.height))
    pg.merge_transformed_page(p,Transformation().scale(s).translate(x,(H-s*float(p.mediabox.height))/2))
for i in range(N//2):
    lo,hi=pos[i],pos[N-1-i]
    pg=PageObject.create_blank_page(width=W,height=H)
    L,R=(lo,hi) if i%2==0 else (hi,lo)
    put(pg,L,0);put(pg,R,W/2)
    if i%2:
        q=PageObject.create_blank_page(width=W,height=H)
        q.merge_transformed_page(pg,Transformation().rotate(180).translate(W,H));pg=q
    w.add_page(pg)
w.compress_identical_objects();w.write(out);print(N//2,'sides',N//4,'sheets')
