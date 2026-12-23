import pymupdf as f, math
d=f.open('new3.pdf');p=d[32];x=p.get_contents()[0]
s=d.xref_stream(x)
s=s.replace(b'34.5 35970.5 725 1054 re\nS\n',b'').replace(b'41.5 35977.5 711 1040 re\nS\n',b'')
for a in (b'.7882 .6588 .4157',b'.6039 .4824 .1843',b'.1216 .1647 .2667'): s=s.replace(a,b'0 0 0')
d.update_stream(x,s)
G=(0,0,0); W,H=p.rect.width,p.rect.height
sh=p.new_shape()
o=24; i=31; r=12
# outer thin line
sh.draw_rect(f.Rect(o,o,W-o,H-o)); sh.finish(color=G,width=0.6)
# inner line with concave corners
pts=[]
def concave(cx,cy,a0):
    return [f.Point(cx+r*math.cos(math.radians(a0+t)),cy+r*math.sin(math.radians(a0+t))) for t in range(0,91,6)]
L,T,R,B=i,i,W-i,H-i
sh.draw_line((L+r,T),(R-r,T)); sh.draw_line((R,T+r),(R,B-r)); sh.draw_line((R-r,B),(L+r,B)); sh.draw_line((L,B-r),(L,T+r))
for (cx,cy,a) in ((L,T,0),(R,T,90),(R,B,180),(L,B,270)):
    sh.draw_polyline(concave(cx,cy,a))
sh.finish(color=G,width=0.4)
# corner diamonds + small dots
def diamond(cx,cy,k):
    sh.draw_polyline([f.Point(cx,cy-k),f.Point(cx+k,cy),f.Point(cx,cy+k),f.Point(cx-k,cy),f.Point(cx,cy-k)])
for cx,cy in ((L,T),(R,T),(R,B),(L,B)): diamond(cx,cy,3.2)
for cx,cy in ((W/2,o),(W/2,H-o)): diamond(cx,cy,3.6)
sh.finish(color=G,fill=G,width=0.3)
# small tick marks flanking mid diamonds
for cy in (o,H-o):
    for dx in (-14,14): sh.draw_circle((W/2+dx,cy),1.1)
sh.finish(color=G,fill=G,width=0)
sh.commit()
d.save('new4.pdf',garbage=4,deflate=True)
p=d[32];p.get_pixmap(dpi=70).save('s.png');p.get_pixmap(dpi=250,clip=f.Rect(10,10,120,120)).save('sc.png')
