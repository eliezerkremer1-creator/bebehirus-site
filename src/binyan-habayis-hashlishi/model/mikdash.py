# מודל הבית השלישי. יחידה = אמה. X צפון(+)/דרום(-), Y מ-0 (פני החומה המזרחית) ועד 500 במערב, Z גובה.
# המידות: יחזקאל מ-מג, הגר"א, והתוכנית שבשקופיות של יוסף רוז. גבהים שלא נתפרשו: ראה README.
import bpy,sys,math,random
from mathutils import Vector
random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
M={}  # material -> (verts,faces)
def add(mat,vs,fs):
    V,F=M.setdefault(mat,([],[])); n=len(V); V+=vs; F+=[tuple(i+n for i in f) for f in fs]
Q=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x0,x1,y0,y1,z0,z1,mat='stone'):
    if x0>x1:x0,x1=x1,x0
    if y0>y1:y0,y1=y1,y0
    j=lambda:random.uniform(.004,.045); x0+=j();y0+=j();z0+=j();x1-=j();y1-=j();z1-=j()   # מונע משטחים חופפים
    add(mat,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],Q)
def prism(poly,z0,z1,mat='stone'):
    a=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
    if a<0: poly=poly[::-1]
    cx=sum(p[0] for p in poly)/len(poly); cy=sum(p[1] for p in poly)/len(poly); rr=max(math.hypot(p[0]-cx,p[1]-cy) for p in poly); k=1-random.uniform(.004,.045)/rr
    poly=[(cx+(x-cx)*k,cy+(y-cy)*k) for x,y in poly]; z0+=random.uniform(.004,.045); z1-=random.uniform(.004,.045)
    n=len(poly); add(mat,[(x,y,z0) for x,y in poly]+[(x,y,z1) for x,y in poly],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def cyl(x,y,r,z0,z1,mat='stone',n=28): prism([(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)],z0,z1,mat)
def cren(x0,x1,y0,y1,z,s=4,h=3,t=2):   # שיניים על שפת קיר (קו אחד)
    dx,dy=abs(x1-x0),abs(y1-y0); L=max(dx,dy); n=max(1,int(L//(2*s))); p=L/n
    for i in range(n):
        a=i*p+(p-s)/2
        if dx>dy: box(min(x0,x1)+a,min(x0,x1)+a+s,y0,y0+t,z,z+h)
        else: box(x0,x0+t,min(y0,y1)+a,min(y0,y1)+a+s,z,z+h)
# מפה מקומית (u לאורך הצד, d עומק מן החומה) -> עולם
def side(k):
    if k=='E': return lambda u,d:(u,d)
    if k=='N': return lambda u,d:(250-d,250+u)
    if k=='S': return lambda u,d:(-250+d,250-u)
def lb(f,u0,u1,d0,d1,z0,z1,mat='stone'):
    a=f(u0,d0); b=f(u1,d1); box(a[0],b[0],a[1],b[1],z0,z1,mat)
F0,F1,F2,F3=0,3.5,7.5,13.5        # הקרקע, חצר חיצונה (7 מעלות), חצר פנימית (8), הבית (12)
WALL=48; GATE=60
# ---------- שער: מן החומה פנימה 50 אמה, רוחב הפתח 10, רוחב כולל 25
def gate(f,d0,s,z,ta_h):
    D=lambda d:d0+s*d
    for sg in (-1,1):
        for y in (6,19,32):       # שלושה תאים 6X6 עם כותליהם
            lb(f,sg*5,sg*12.5,D(y),D(y+1),z,z+ta_h); lb(f,sg*5,sg*12.5,D(y+7),D(y+8),z,z+ta_h)
            lb(f,sg*11.5,sg*12.5,D(y),D(y+8),z,z+ta_h)
            lb(f,sg*5,sg*6,D(y),D(y+2),z,z+ta_h); lb(f,sg*5,sg*6,D(y+6),D(y+8),z,z+ta_h)
            lb(f,sg*5,sg*12.5,D(y),D(y+8),z+ta_h-1.5,z+ta_h)
        # כותלי האולמות, 25 אמה
        for y in (13,19,26,32): lb(f,sg*12.5,sg*30,D(y),D(y+1),z,z+ta_h*.8)
        lb(f,sg*5,sg*11,D(40),D(47),z,z+GATE)          # אולם השער והאיל, 60 גובה
        c=f(sg*8,D(47)); cyl(c[0],c[1],3,z,z+GATE); cyl(c[0],c[1],3.5,z+GATE-2,z+GATE)
        lb(f,sg*4.6,sg*11.4,D(39.6),D(47),z+GATE-2,z+GATE)
    
    lb(f,-5,5,D(40),D(44),z+GATE-9,z+GATE-2)
def steps(f,u0,u1,d_top,s,n,z_top,rise=.5,run=1.2,flare=.0,mat='stone'):
    for i in range(n):
        z=z_top-rise*(i+1); lb(f,u0-flare*i,u1+flare*i,d_top,d_top+s*run*(i+1),z-rise*0-.0-10,z,mat)
def arcade(f,u0,u1,d,z,h,n,dep=6,back=True):
    w=(u1-u0)/n; ow=w*.6; oh=h*.68
    lb(f,u0,u1,d-dep,d,z+oh,z+h)
    for i in range(n+1):
        a=u0+i*w-(w-ow)/2; b=a+(w-ow); lb(f,max(a,u0),min(b,u1),d-dep,d,z,z+oh)
        # קשת בראש הפתח
    for i in range(n):
        c=u0+(i+.5)*w; r=ow/2; m=8
        for j in range(m):
            t0,t1=math.pi*j/m,math.pi*(j+1)/m
            for sg,(ta,tb_) in ((0,(t0,t1)),):
                x0,x1=c+r*math.cos(tb_),c+r*math.cos(ta); hh=max(r*math.sin(ta),r*math.sin(tb_))
                lb(f,x0,x1,d-dep,d,z+oh-r+hh,z+oh+.01)
def court_row(f,u0,u1,tiers,wall_d=6):
    for i,(d,z0,z1,n) in enumerate(tiers):
        lb(f,u0,u1,wall_d-.5,d-6,z0,z1); arcade(f,u0,u1,d,z0,z1-z0,n)
        lb(f,u0,u1,d-.6,d,z1,z1+1.4)          # מעקה
# ---------- הר, רחבות
box(-262,262,-12,512,-14,F0,'pave')
box(-250,250,0,500,-2,F1,'pave')
# ---------- החומה החיצונה, עובי 6
E,N,S=side('E'),side('N'),side('S')
for f,L in ((E,250),(N,250),(S,250)):
    for sg in (-1,1): lb(f,sg*5,sg*L,0,6,F0,WALL)
    lb(f,-5,5,0,6,F1+50*.6,WALL)
box(-250,250,494,500,F0,WALL)
for a in (0,498): cren(-250,250,a,a,WALL)
for x in (-250,248): cren(x,x,0,500,WALL)
for f in (E,N,S): 
    gate(f,0,1,F1,30); steps(f,-8,8,0,-1,7,F1,.5,1.6,1.6)
# ---------- הרצפות והלשכות: שלוש רצפות זו על גב זו, העליונות קצרות
T=[(50,F1,F1+13,0),(40,F1+13,F1+26,0),(30,F1+26,F1+39,0)]
for f in (E,N,S):
    for sg in (-1,1):
        u0,u1=sorted((sg*32,sg*204)); court_row(f,u0,u1,[(d,a,b,14) for d,a,b,_ in T])
        lb(f,sg*12.5,sg*32,6,14,F1,F1+39)
# ---------- ארבע החצרות הקטורות במקצועות, 40 על 30, בלי קירוי (מו, כא-כב)
for sx in (-1,1):
    for y0,y1 in ((6,46),(454,494)):
        X0,X1=sx*212,sx*244
        yi=y1 if y0<100 else y0-2+0
        box(sx*210,sx*212,y0,y1,F1,F1+24) if False else None
        ym=(y0+y1)/2
        box(sx*212,sx*214,y0,ym-4,F1,F1+20); box(sx*212,sx*214,ym+4,y1,F1,F1+20); box(sx*212,sx*214,ym-4,ym+4,F1+13,F1+20)
        w=(46,48) if y0<100 else (452,454); box(sx*210,sx*244,w[0],w[1],F1,F1+20)
# ---------- רחבת החצר הפנימית, מוקפת שמונה מעלות
P=lambda pts:[((x-620)/2.132,(1157-y)/2.132) for x,y in pts]
C=[(-109,130),(109,130),(109,361.6),(55,415.6),(-55,415.6),(-109,361.6)]
B1=[]
def grow(poly,g):
    cx=sum(p[0] for p in poly)/len(poly); cy=sum(p[1] for p in poly)/len(poly); out=[]; n=len(poly)
    a=sum(poly[i][0]*poly[(i+1)%n][1]-poly[(i+1)%n][0]*poly[i][1] for i in range(n)); q=poly if a>0 else poly[::-1]
    for i in range(n):
        p0,p1,p2=(Vector(q[i-1]),Vector(q[i]),Vector(q[(i+1)%n])); e0=(p1-p0).normalized(); e1=(p2-p1).normalized()
        n0=Vector((e0.y,-e0.x)); n1=Vector((e1.y,-e1.x)); b=(n0+n1).normalized(); p=p1+b*(g/b.dot(n0)); out.append((p.x,p.y))
    return out
for i in range(8):
    z=F2-.5*i
    for pl in [C]+B1: prism(grow(pl,.9*i+.4),F1-1,z,'pave' if i==0 else 'stone')
# ---------- החצר הפנימית 100 על 100, כתלים 6
IW=F2+38
for sg in (-1,1):
    for a,b in ((194,245),(255,300)): box(sg*50,sg*56,a,b,F2,IW)
    box(sg*50,sg*56,245,255,F2+30,IW)
    box(sg*5,sg*56,194,200,F2,IW)
    cren(sg*50 if sg<0 else 54,sg*50 if sg<0 else 54,194,300,IW)
    cren(sg*50 if sg>0 else -54,sg*50 if sg>0 else -54,194,300,IW)
box(-5,5,194,200,F2+30,IW); cren(-56,56,194,194,IW); cren(-56,56,198,198,IW)
fE=lambda u,d:(u,200-d); fN=lambda u,d:(50+d,250+u); fS=lambda u,d:(-50-d,250-u)
for f in (fE,fN,fS): gate(f,0,1,F2,26)
# ---------- לשכות השרים והכהנים אצל השערים הפנימיים (מ, מד-מו)
def room(x0,x1,y0,y1,z0,h,mat='stone',door=None):
    box(x0,x1,y0,y1,z0,z0+h); 
    for (a,b,c,d) in ((x0,x1,y0,y0),(x0,x1,y1-1.5,y1-1.5)): cren(a,b,c,d,z0+h,3,2,1.5)
    for (a,b,c,d) in ((x0,x0,y0,y1),(x1-1.5,x1-1.5,y0,y1)): cren(a,b,c,d,z0+h,3,2,1.5)
room(64,97,201,219,F2,17); room(31,48,154,193,F2,17)
# ---------- ארבע הלשכות (פרק מב): מערביות 50 עד 100 בשיפוע, מזרחיות 50 על 50; שלוש קומות
def storeys(poly,z,H=13,n=3,ins=(0,3,6)):
    for i in range(n):
        q=grow(poly,-ins[i]); prism(q,z+i*H,z+(i+1)*H); prism(grow(q,.5),z+(i+1)*H-1,z+(i+1)*H)
def slit(x0,x1,y0,y1,z0,z1): box(x0,x1,y0,y1,z0,z1,'dark')
for sg in (-1,1):
    w=[(sg*55,310),(sg*105,310),(sg*105,360),(sg*55,410)]
    storeys(w,F2)
    e=[(sg*55,184),(sg*105,184),(sg*105,134),(sg*55,134)]
    # הגדר המסבב את הלשכות (מב, ז)
    gz=F2+9
    box(sg*106.5,sg*108,308,361,F1,gz); box(sg*106.5,sg*108,132.5,186,F1,gz); box(sg*53,sg*108,131,132.5,F1,gz)
    prism([(sg*106.5,360.6),(sg*108,361.2),(sg*55,414.2),(sg*55,412.1)],F1,gz)
    storeys(e,F2)
    for i in range(3):
        for k in range(5):
            u=e[0][0]+sg*(8+8.4*k); slit(u-1.3,u+1.3,e[2][1]+3*i-.55,e[2][1]+3*i+1,F2+13*i+3,F2+13*i+9)
            xo=max(e[1][0]*sg,0)*sg-sg*3*i; y=e[2][1]+7+8.4*k; slit(xo-1,xo+1.0,y-1.3,y+1.3,F2+13*i+3,F2+13*i+9)
            xo=w[1][0]-sg*3*i; y=w[0][1]+7+8.4*k; slit(xo-1,xo+1.0,y-1.3,y+1.3,F2+13*i+3,F2+13*i+9)
            u=w[0][0]+sg*(8+8.4*k); slit(u-1.3,u+1.3,w[0][1]+3*i-.55,w[0][1]+3*i+1,F2+13*i+3,F2+13*i+9)
# ---------- אתיקים: שלושה כתלים זה אצל זה, מן הבית ועד הרצפות
for sg in (-1,1):
    for y in (332,364.5,397):
        for (a,b) in ((35,56),(110,204)):
            n=1 if b==56 else 4; ww=(b-a)/n; z0=F2 if b==56 else F1
            box(sg*a,sg*b,y-1.5,y+1.5,F2+30,F2+42)
            for k in range(n+1):
                c=a+k*ww; box(sg*max(a,c-2.5),sg*min(b,c+2.5),y-1.5,y+1.5,z0-1,F2+30)
        box(sg*56,sg*110,y-1.5,y+1.5,F2+30,F2+42)
# ---------- הבית
H=F2+100
prism([(-50,300),(50,300),(50,400),(-50,400)],F2-1,F2+.2,'pave')
box(-35,35,300,400,F2,F3)
# האולם: 100 חזית, פתח 20, כתפות עם חלונות
UW=F2+46
for sg in (-1,1):
    box(sg*10,sg*50,300,303,F2,UW); box(sg*44,sg*50,300,320,F2,UW); box(sg*16,sg*50,316,320,F2,UW)
    box(sg*16,sg*50,303,316,UW-2,UW-1)
    cren(sg*21,sg*50,300,300,UW); cren(sg*50 if sg<0 else 48,sg*50 if sg<0 else 48,300,320,UW)
    for c in (30,37): box(sg*(c-1.5),sg*(c+1.5),299.8,301,F3+12,F3+26,'dark')
    box(sg*10,sg*16,300,314,F2,H)
    cyl(sg*13,298,3,F2,F3+43); box(sg*10,sg*16,298,301,F2,F3+43); cyl(sg*13,298,3.4,F3+40,F3+43); cyl(sg*13,298,3.4,F2,F3+1.5)     # האילים
    for x in (9.4,16.6): cyl(sg*x,297.6,.8,F2,F3+40)                           # העמודים
box(-16,16,300,314,F3+43,H); 
for i in range(5): box(-(11+i),11+i,294.6,303,F3+40+i*1.5,F3+41.5+i*1.5,'wood')   # העב עץ
box(-10,10,314,320,F3,F3+20) if False else None
for sg in (-1,1): box(sg*5,sg*16,314,320,F3,H)
box(-5,5,314,320,F3+20,H)
box(-5,5,318,319,F3,F3+20,'gold')
for x in (-2.5,0,2.5): box(x-.08,x+.08,317.9,318.2,F3,F3+20,'dark')
# גוף ההיכל וקדש הקדשים: 20 חלל וכתלים 6, וסביבו התאים
box(-16,16,314,391,F3+20,H); box(-16,16,320,391,F3,F3+21)
for sg in (-1,1):
    for i,(ins,h) in enumerate(((0,18),(1,36),(2,54))): box(sg*16,sg*(35-ins),320,400-ins,F2,F2+h)
for ins,h in ((0,18),(1,36),(2,54)): box(-35+ins,35-ins,390,400-ins,F2,F2+h)
for sg in (-1,1):
    cren(sg*33 if sg<0 else 31.5,sg*33 if sg<0 else 31.5,320,398,F2+54,3,2,1.5)
    for k in range(6): box(sg*15.5,sg*16.2,328+k*11,331+k*11,F2+66,F2+84,'dark')
    for i in range(3):
        for k in range(5): box(sg*(34.7-i),sg*(35.1-i),328+k*14.5,330+k*14.5,F2+18*i+6,F2+18*i+13,'dark')
cren(-33,33,396.5,396.5,F2+54,3,2,1.5)
for x in (-16,14.5): cren(x,x,300,391,H,3,2.5,1.5)
for y in (300,389.5): cren(-16,16,y,y,H,3,2.5,1.5)
box(-16.6,16.6,299.4,391.6,H-2.5,H-.8)
# שתים עשרה מעלות לאולם
for i in range(12): box(-21,21,294.5-(i+1)*1.25,300.5,F2-.5,F3-.5*(i+1)+.5*0)
box(-21,21,294.5,300.5,F2-.5,F3)
# ---------- המזבח: יסוד 16, סובב 14, גבול חצי אמה, ראש 12, קרנות; כבש בדרום נוטה למזרח
Y=270.4; z=F2
def alt(h,z0,z1,mat='altar'): box(-h,h,Y-h,Y+h,z0,z1,mat)
alt(8,z,z+2); alt(7,z+2,z+6); alt(7.5,z+5.6,z+6); alt(6,z+6,z+9)
for a in (-1,1):
    for b in (-1,1): box(a*5,a*6,Y+b*5,Y+b*6,z+9,z+10,'altar')
r0,r1=Y-5,Y+3
add('altar',[(-6,r0,z),(-40,r0,z),(-6,r0,z+9),(-6,r1,z),(-40,r1,z),(-6,r1,z+9)],[(0,2,1),(3,4,5),(1,2,5,4),(0,3,5,2),(0,1,4,3)])
cyl(-37,283,2.2,z,z+1.2,'bronze'); cyl(-37,283,1.2,z+1.2,z+2.4,'bronze'); cyl(-37,283,2.6,z+2.4,z+4.6,'bronze')
# ---------- הר הבית מסביב
import mathutils
n=360; R=5200; vs=[];fs=[]
for j in range(n+1):
    for i in range(n+1):
        def w(t): return math.copysign(abs(t)**2.4,t)
        x=w(i/n*2-1)*R; y=250+w(j/n*2-1)*R
        d=max(abs(x)-270,abs(y-250)-270,0); nz=mathutils.noise.fractal(Vector((x/160,y/160,0)),1,2,6)
        rg=mathutils.noise.ridged_multi_fractal(Vector((x/90,y/90,3)),1,2,6,1,2); hz=-1-min(d*.36,150)-min(max(d-6,0),1)*2+(rg-1)*min(d*.12,16)+nz*min(max(d-60,0)*.12,70)
        if d==0: hz=-3
        vs.append((x,y,hz))
for j in range(n):
    for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
add('hill',vs,fs)
# ================= חומרים
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    plain={'dark':((.03,.022,.015),.9,0),'gold':((.75,.47,.12),.32,1),'bronze':((.45,.24,.09),.35,1),'wood':((.32,.17,.07),.6,0)}
    if name in plain:
        c,r,me=plain[name]; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me; return m
    b.inputs['Roughness'].default_value=.85
    g=N('ShaderNodeNewGeometry')
    if name=='hill':
        nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.05; nz.inputs['Detail'].default_value=15; nz.inputs['Roughness'].default_value=.72; L(g.outputs['Position'],nz.inputs['Vector'])
        r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.4; r.color_ramp.elements[0].color=(.085,.095,.04,1); r.color_ramp.elements[1].position=.56; r.color_ramp.elements[1].color=(.36,.28,.17,1)
        L(nz.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=3; L(nz.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
    sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0]); sn=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sn.inputs[0])
    def ab(s): a=N('ShaderNodeMath'); a.operation='ABSOLUTE'; L(s,a.inputs[0]); q=N('ShaderNodeMath'); q.operation='GREATER_THAN'; L(a.outputs[0],q.inputs[0]); q.inputs[1].default_value=.6; return q.outputs[0]
    def mix(f,a,c): x=N('ShaderNodeMix'); x.data_type='FLOAT'; L(f,x.inputs[0]); L(a,x.inputs[2]); L(c,x.inputs[3]); return x.outputs[0]
    fz,fx=ab(sn.outputs[2]),ab(sn.outputs[0])
    u=mix(fz,mix(fx,sp.outputs[0],sp.outputs[1]),sp.outputs[0]); v=mix(fz,sp.outputs[2],sp.outputs[1])
    co=N('ShaderNodeCombineXYZ'); L(u,co.inputs[0]); L(v,co.inputs[1])
    br=N('ShaderNodeTexBrick'); L(co.outputs[0],br.inputs['Vector'])
    bw,rh,ms={'stone':(3.2,1.4,.035),'pave':(5,5,.05),'altar':(2.6,1,.02)}[name]
    br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=bw; br.inputs['Row Height'].default_value=rh; br.inputs['Mortar Size'].default_value=ms; br.inputs['Bias'].default_value=-.1
    c1,c2,cm={'stone':((.62,.45,.26),(.52,.36,.20),(.33,.23,.13)),'pave':((.52,.42,.29),(.45,.36,.25),(.33,.26,.17)),'altar':((.72,.66,.56),(.72,.66,.56),(.60,.54,.45))}[name]
    for k,c in zip(('Color1','Color2','Mortar'),(c1,c2,cm)): br.inputs[k].default_value=(*c,1)
    nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.35 if name!='altar' else 1.2; nz.inputs['Detail'].default_value=9; L(g.outputs['Position'],nz.inputs['Vector'])
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.82; mr.inputs[4].default_value=1.12; L(nz.outputs[0],mr.inputs[0])
    vm=N('ShaderNodeVectorMath'); vm.operation='SCALE'; L(br.outputs[0],vm.inputs[0]); L(mr.outputs[0],vm.inputs['Scale']); L(vm.outputs[0],b.inputs['Base Color'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.12; L(nz.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return m
for k,(V,F) in M.items():
    me=bpy.data.meshes.new(k); me.from_pydata(V,[],F); me.materials.append(mat(k)); o=bpy.data.objects.new(k,me); bpy.context.scene.collection.objects.link(o)
    if k=='hill': me.shade_smooth()
# ================= אור, מצלמה, רינדור
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'
view,W,spp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
sc.render.resolution_x=W; sc.render.resolution_y=W*9//16; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.45
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground')
bg.inputs[0].default_value=(.40,.58,.90,1); bg.inputs[1].default_value=.75
tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
rp.color_ramp.elements[0].position=0; rp.color_ramp.elements[0].color=(.80,.84,.88,1); rp.color_ramp.elements[1].position=.55; rp.color_ramp.elements[1].color=(.16,.36,.80,1)
sl=bpy.data.lights.new('sun','SUN'); sl.energy=3.6; sl.angle=.01; sl.color=(1,.93,.80); so=bpy.data.objects.new('sun',sl); sc.collection.objects.link(so)
CAM={'courts':((-215,-330,400),(-4,232,-2),35,(-.75,-.6,.95)),
     'facade':((-27,205,42),(1,300,38),17.5,(-.55,-.9,1.0)),
     'altar':((-36,226,36),(-15,270,9.5),32,(.55,-.9,1.1))}
loc,tgt,lens,sd=CAM[view]
so.rotation_euler=Vector(sd).to_track_quat('Z','Y').to_euler()
cd=bpy.data.cameras.new('c'); cd.lens=lens; cd.clip_end=6000; co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); co.location=loc
co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=co
sc.render.filepath=out; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
