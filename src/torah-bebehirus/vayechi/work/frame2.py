import pymupdf as f, math
d=f.open('new3.pdf');p=d[32];x=p.get_contents()[0]
s=d.xref_stream(x)
s=s.replace(b'34.5 35970.5 725 1054 re\nS\n',b'').replace(b'41.5 35977.5 711 1040 re\nS\n',b'')
for a in (b'.7882 .6588 .4157',b'.6039 .4824 .1843',b'.1216 .1647 .2667'): s=s.replace(a,b'0 0 0')
d.update_stream(x,s)
K=(0,0,0); W,H=p.rect.width,p.rect.height
sh=p.new_shape()
o=20; i=34; m=(o+i)/2; c=24  # c = corner box size
P=f.Point
# outer double line (thick-thin)
sh.draw_rect(f.Rect(o,o,W-o,H-o)); sh.finish(color=K,width=1.1)
sh.draw_rect(f.Rect(o+2.6,o+2.6,W-o-2.6,H-o-2.6)); sh.finish(color=K,width=0.35)
# inner line, interrupted by corner boxes
L,T,R,B=i,i,W-i,H-i
e=o+c+6
sh.draw_line((e,T),(W-e,T)); sh.draw_line((R,e),(R,H-e)); sh.draw_line((W-e,B),(e,B)); sh.draw_line((L,H-e),(L,e))
sh.finish(color=K,width=0.5)
# dotted band between, skipping corner and center ornaments
def dots(a,b):
    n=int(abs(b-a)/5.5)
    return [a+(b-a)*k/n for k in range(n+1)]
for xx in dots(o+c+14, W/2-34)+dots(W/2+34, W-o-c-14):
    for yy in (m,H-m): sh.draw_circle((xx,yy),0.55)
for yy in dots(o+c+14, H/2-22)+dots(H/2+22, H-o-c-14):
    for xx in (m,W-m): sh.draw_circle((xx,yy),0.55)
sh.finish(color=K,fill=K,width=0)
def diamond(cx,cy,k,fill=True):
    sh.draw_polyline([P(cx,cy-k),P(cx+k,cy),P(cx,cy+k),P(cx-k,cy),P(cx,cy-k)])
    sh.finish(color=K,fill=K if fill else None,width=0.5)
# corner ornaments
for sx,sy in ((1,1),(-1,1),(1,-1),(-1,-1)):
    cx=o+c/2+6 if sx>0 else W-o-c/2-6; cy=o+c/2+6 if sy>0 else H-o-c/2-6
    # square box
    sh.draw_rect(f.Rect(cx-c/2,cy-c/2,cx+c/2,cy+c/2)); sh.finish(color=K,width=0.6)
    sh.draw_rect(f.Rect(cx-c/2+2.5,cy-c/2+2.5,cx+c/2-2.5,cy+c/2-2.5)); sh.finish(color=K,width=0.3)
    diamond(cx,cy,6.5,False); diamond(cx,cy,2.6)
    # little petals toward the inside
    for ang in (0,90,180,270):
        px=cx+9.2*math.cos(math.radians(ang)); py=cy+9.2*math.sin(math.radians(ang))
        sh.draw_circle((px,py),0.9)
    sh.finish(color=K,fill=K,width=0)
# top / bottom center ornaments
for cy,sy in ((m,1),(H-m,-1)):
    cx=W/2
    diamond(cx,cy,5.2,False); diamond(cx,cy,2.2)
    for sx in (1,-1):
        # scroll: two arcs
        pts=[P(cx+sx*(8+14*t/180), cy-4.5*math.sin(math.radians(t))) for t in range(0,181,10)]
        sh.draw_polyline(pts); sh.finish(color=K,width=0.5)
        pts=[P(cx+sx*(22+8*t/180), cy+3*math.sin(math.radians(t))) for t in range(0,181,10)]
        sh.draw_polyline(pts); sh.finish(color=K,width=0.5)
        sh.draw_circle((cx+sx*31.5,cy),0.9); sh.finish(color=K,fill=K,width=0)
# side center ornaments
for cx in (m,W-m):
    cy=H/2
    diamond(cx,cy,5.2,False); diamond(cx,cy,2.2)
    for sy in (1,-1):
        pts=[P(cx-3.5*math.sin(math.radians(t)), cy+sy*(8+10*t/180)) for t in range(0,181,10)]
        sh.draw_polyline(pts); sh.finish(color=K,width=0.5)
        sh.draw_circle((cx,cy+sy*20.5),0.9); sh.finish(color=K,fill=K,width=0)
sh.commit()
d.save('new4.pdf',garbage=4,deflate=True)
p=d[32];p.get_pixmap(dpi=70).save('s.png');p.get_pixmap(dpi=200,clip=f.Rect(10,10,170,110)).save('sc.png')
