import sys
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
src=PdfReader(sys.argv[1]); n=len(src.pages); assert n%4==0,n
W,H=841.89,595.28; hw=W/2
def half(pg,x):
    w,h=float(pg.mediabox.width),float(pg.mediabox.height); s=min(hw/w,H/h)
    return pg,Transformation().scale(s).translate(x+(hw-w*s)/2,(H-h*s)/2)
def sheet(l,r,rot):
    out=PageObject.create_blank_page(width=W,height=H)
    for i,x in ((l,0),(r,hw)):
        pg,t=half(src.pages[i-1],x); out.merge_transformed_page(pg,t)
    if rot: out.rotate(180)
    return out
cov=PdfWriter(); inn=PdfWriter()
for k in range(1,n//4+1):
    w=cov if k==1 else inn
    w.add_page(sheet(2*k-1,n-2*k+2,False))
    w.add_page(sheet(n-2*k+1,2*k,True))
cov.write(sys.argv[2]); inn.write(sys.argv[3]); print(n, n//4,'sheets')
