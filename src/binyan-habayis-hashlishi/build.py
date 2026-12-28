import re,copy,sys,math
sys.path.insert(0,'/home/claude/rose'); 
from ld import plain
from pptx import Presentation
from pptx.util import Pt,Emu
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree
VIL='Guttman Vilna'
T={};ch=None
for l in open('/home/claude/rose/src/יחזקאל.txt',encoding='utf8'):
    l=l.strip(); m=re.match(r'<h2>פרק (\S+)</h2>',l)
    if m: ch=m.group(1); continue
    l=re.sub(r'<span class="mam-kq-k">\((.*?)\)</span>\s*<span class="mam-kq-q">\[(.*?)\]</span>',r'[\2] (\1)',l)
    l=re.sub(r'<[^>]+>','',l).replace('&thinsp;',' ').replace('&nbsp;',' '); l=re.sub(r'\{.\}','',l)
    m=re.match(r'\((\S+?)\) (.*)',l)
    if m and ch:
        t=re.sub(r'\s+',' ',m.group(2)).strip()
        assert '&' not in t,t
        t=re.sub(r'\)(?=[א-ת])',') ',t)
        t=t.replace('יְהֹוִה','ה׳')
        T[(ch,m.group(1))]=re.sub(r'(י[\u0591-\u05c7]*ה[\u0591-\u05c7]*ו[\u0591-\u05c7]*ה[\u0591-\u05bd\u05bf\u05c4\u05c5]*)(?=[\s׃־]|$)',lambda m:'ה׳',t)
prs=Presentation('/home/claude/rose/in.pptx')
orig=list(prs.slides); LAY=prs.slide_layouts[5]
lst=prs.slides._sldIdLst; oid={i+1:e for i,e in enumerate(lst)}
last={}
def place(anchor):
    e=lst[-1]; lst.remove(e); (last.get(anchor) if last.get(anchor) is not None else oid[anchor]).addnext(e); last[anchor]=e
def font(r,name=None,size=None,color=None,bold=None):
    if size: r.font.size=Pt(size)
    if bold is not None: r.font.bold=bold
    if color=='acc': r.font.color.theme_color=TC.ACCENT_1
    elif color: r.font.color.rgb=RGBColor.from_string(color)
    rp=r._r.get_or_add_rPr(); rp.set('lang','he-IL')
    if name:
        r.font.name=name
        cs=etree.SubElement(rp,qn('a:cs')); cs.set('typeface',name)
def rtl(p,al='r'):
    pp=p._p.get_or_add_pPr(); pp.set('rtl','1'); pp.set('algn',al)
def tb(s,x,y,w,h,text='',size=14,al='ctr',color=None,bold=None,name=None,anchor=MSO_ANCHOR.MIDDLE,rot=0,wrap=True):
    b=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h)); f=b.text_frame; f.word_wrap=wrap
    f.margin_left=f.margin_right=Pt(2); f.margin_top=f.margin_bottom=Pt(1); f.vertical_anchor=anchor
    for i,t in enumerate(text.split('\n')):
        p=f.paragraphs[0] if i==0 else f.add_paragraph(); rtl(p,al); r=p.add_run(); r.text=t; font(r,name,size,color,bold)
    b.rotation=rot; return b
def box(s,x,y,w,h,text='',fill=None,line='404040',size=12,shape=S.RECTANGLE,color='000000',lw=1.25,bold=None,rot=0):
    b=s.shapes.add_shape(shape,Pt(x),Pt(y),Pt(w),Pt(h)); 
    if fill: b.fill.solid(); b.fill.fore_color.rgb=RGBColor.from_string(fill)
    else: b.fill.background()
    if line: b.line.color.rgb=RGBColor.from_string(line); b.line.width=Pt(lw)
    else: b.line.fill.background()
    b.shadow.inherit=False
    if text:
        f=b.text_frame; f.word_wrap=True; f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=Pt(1); f.vertical_anchor=MSO_ANCHOR.MIDDLE
        for i,t in enumerate(text.split('\n')):
            p=f.paragraphs[0] if i==0 else f.add_paragraph(); rtl(p,'ctr'); r=p.add_run(); r.text=t; font(r,None,size,color,bold)
    return b
def line(s,x1,y1,x2,y2,color='E97132',w=2,arrow=False,dash=False):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x1),Pt(y1),Pt(x2),Pt(y2)); c.line.color.rgb=RGBColor.from_string(color); c.line.width=Pt(w)
    ln=c.line._get_or_add_ln()
    if dash: etree.SubElement(ln,qn('a:prstDash')).set('val','dash')
    if arrow: etree.SubElement(ln,qn('a:tailEnd')).set('type','triangle')
def compass(s,x,y,n='up'):
    d={'up':('צפון','דרום','מזרח','מערב'),'mapE':('צפון','דרום','מזרח','מערב')}['up']
    tb(s,x,y,44,14,'צפון',10);tb(s,x,y+34,44,14,'דרום',10);tb(s,x+30,y+17,36,14,'מזרח',10);tb(s,x-22,y+17,36,14,'מערב',10)
    line(s,x+22,y+15,x+22,y+33,'404040',1)
def table(s,x,y,w,rows,cols,size=14,rh=28):
    n=len(rows[0]); g=s.shapes.add_table(len(rows),n,Pt(x),Pt(y),Pt(w),Pt(rh*len(rows))); t=g.table
    t._tbl.tblPr.set('rtl','1')
    for j,c in enumerate(cols): t.columns[j].width=Pt(w*c)
    for i,r in enumerate(rows):
        t.rows[i].height=Pt(rh)
        for j,v in enumerate(r):
            c=t.cell(i,j); c.margin_left=c.margin_right=Pt(5); c.margin_top=c.margin_bottom=Pt(2); c.vertical_anchor=MSO_ANCHOR.MIDDLE
            c.fill.solid(); c.fill.fore_color.rgb=RGBColor.from_string('156082' if i==0 else ('FFFFFF' if i%2 else 'EAF3F7'))
            
            for z,vv in enumerate(v.split('\n')):
                p=c.text_frame.paragraphs[0] if z==0 else c.text_frame.add_paragraph(); rtl(p,'r'); q=p.add_run(); q.text=vv; font(q,None,size,'FFFFFF' if i==0 else '000000',i==0)
# ---------- figures. area x 480..940, y 20..500
B='CFE3EC';O='F6C6AD';G='E8E8E8';Y='FFF2B3';W='8C8C8C'
def f_yovel(s):
    table(s,60,120,840,[['מן היובל ועד הנבואה','שנים'],['משנת שמונה עשרה ליאשיהו (שנת היובל) עד סוף מלכותו','14'],['מלכות יהויקים, עד שגלה יהויכין','11'],['מלכות צדקיהו, עד חורבן הבית','11'],['מחורבן הבית עד הנבואה','14'],['סך הכול: יובל','50']],[.86,.14],18,33)
    tb(s,60,326,840,60,'״בעשרים וחמש שנה לגלותנו״ – אחת עשרה שנות צדקיהו וארבע עשרה שאחרי החורבן.',18,'r')
    tb(s,60,372,840,60,'ומכניסתם לארץ: 440 שנה עד בניין הבית ו-410 שעמד הבית הן 850 שנה, שבעה עשר יובלות. ומפני שלא מנו יובלות בארבע עשרה השנים שכבשו וחילקו, חל היובל ארבע עשרה שנה אחרי החורבן.',18,'r')
    tb(s,60,440,840,40,'ערכין יב, א: ״איזו היא שנה שראש השנה בעשור לחדש – הוי אומר זה יובל״',18,'r','156082')
def f_plan(s):
    # E on right; scale 4pt/amah ; W-E: 90 =360
    k=4.3;x=500;y=190
    parts=[(6,W,''),(20,Y,'קדש\nהקדשים\n20'),(4,W,''),(40,B,'היכל\n40'),(6,W,''),(11,G,'אולם\n11'),(3,W,'')]
    H=20*k
    box(s,x,y-6*k,79*k-3*k,6*k,'',W);box(s,x,y+H,79*k-3*k,6*k,'',W)
    cx=x
    for w,c,t in parts[:5]:
        box(s,cx,y,w*k,H,t,c,size=13); cx+=w*k
    box(s,cx-0,y-0*k,11*k,H,'אולם\n11',G,size=13); cx+=11*k
    box(s,cx,y-12,3*k,H+24,'',W)
    box(s,x+70*k-1,y+5*k,6*k+2,10*k,'פתח\n10',"FFFFFF",size=9,line='404040')
    tb(s,x+26*k,y+H+30,40*k,20,'40 אמה ממזרח למערב',12)
    tb(s,x+6*k,y-6*k-24,20*k,20,'20 אמה',12)
    tb(s,x+30*k,y+6,38,18,'רוחב 20',10)
    compass(s,700,360); tb(s,500,440,430,20,'הרוחב מצפון לדרום, האורך ממערב למזרח (שרטוט סכמטי)',11,color='606060')
def f_cells(s):
    x=560;y=120;k=5
    box(s,x+40,y+50,250,100,'ההיכל וקדש הקדשים',B,size=16)
    for i in range(5):
        box(s,x+40+i*50,y,48,36,str(i+1),Y,size=14); box(s,x+40+i*50,y+164,48,36,str(i+1),Y,size=14)
    box(s,x-12,y+50,38,100,'1',Y,size=14)
    tb(s,x+40,y-26,250,22,'חמישה תאים בצפון',14); tb(s,x+40,y+204,250,22,'חמישה תאים בדרום',14); tb(s,x-60,y+90,46,22,'במערב',13)
    tb(s,x-60,y+250,400,60,'11 תאים בכל קומה × 3 קומות = 33',20,color='156082',bold=True)
def strip(s,parts,x,y,w,h,tot,lab=11):
    k=w/tot;cx=x
    for i,(n,c,t) in enumerate(parts):
        box(s,cx,y,n*k,h,str(n),c,size=12)
        yy=y+h+6+(i%3)*30
        line(s,cx+n*k/2,y+h,cx+n*k/2,yy+2,'808080',.75); q=tb(s,cx+n*k/2-min(45,8+len(t)*2.9),yy,min(90,16+len(t)*5.8),14 if len(t)<16 else 28,t,lab); q.fill.solid(); q.fill.fore_color.rgb=RGBColor(255,255,255)
        cx+=n*k
def f_width(s):
    side=[(5,W,'כותל חיצון'),(4,Y,'התא'),(5,W,'כותל התא'),(5,'FFFFFF','המונח'),(6,W,'כותל הבית')]
    p=side+[(20,B,'רוחב הבית')]+side[::-1]
    tb(s,480,120,460,28,'שבעים אמה מצפון לדרום',18,color='156082',bold=True)
    strip(s,p,490,170,440,70,70,10)
    tb(s,480,360,460,30,'25 + 20 + 25 = 70',20,bold=True); tb(s,480,390,460,24,'(5 + 4 + 5 + 5 + 6 = 25 מכל צד)',14)
def f_length(s):
    p=[(6,W,'יסוד כותל התא'),(4,Y,'התא המערבי'),(6,W,'כותל מערבי'),(20,Y,'קדש הקדשים'),(4,W,'הכותל שבין ההיכל לקדש הקדשים'),(40,B,'ההיכל'),(6,W,'כותל ההיכל'),(11,G,'האולם'),(3,W,'כותל האולם')]
    tb(s,480,110,460,28,'מאה אמה ממערב למזרח',18,color='156082',bold=True)
    strip(s,p,490,165,440,70,100,10)
    tb(s,480,372,460,30,'6 + 20 + 4 + 40 + 6 + 11 + 3 = 90',18,bold=True); tb(s,480,400,460,30,'90 + 4 + 6 = 100',18,bold=True)
    tb(s,480,138,100,20,'← מערב',11); tb(s,840,138,100,20,'מזרח →',11)
def f_front(s):
    x=500;y=150
    box(s,x+63,y,294,120,'רוחב הבניין\n70',B,size=16); box(s,x,y+60,63,60,'15',O,size=16); box(s,x+357,y+60,63,60,'15',O,size=16)
    line(s,x,y+145,x+420,y+145,'404040',1.5); tb(s,x+110,y+150,200,28,'100 אמה',20,bold=True)
    tb(s,x,y+190,420,24,'חזית הבית, כפי שהיא נראית לעומד ממזרח (שרטוט סכמטי)',12,color='606060')
def f_doors(s):
    x=560;y=150
    box(s,x,y,60,150,'מזוזה',G,size=13);box(s,x+260,y,60,150,'מזוזה',G,size=13)
    for i in range(4): box(s,x+62+i*49.5,y,47,150,'',O if i in(0,3) else Y)
    tb(s,x+62,y+155,97,22,'דלת אחת',14); tb(s,x+161,y+155,97,22,'דלת אחת',14)
    tb(s,x-40,y-50,400,26,'כל דלת נקפלת לשתים',18,color='156082',bold=True)
def poly(s,pts,text,fill,size=14):
    fb=s.shapes.build_freeform(Pt(pts[0][0]),Pt(pts[0][1]),scale=1.0); fb.add_line_segments([(Pt(a),Pt(c)) for a,c in pts[1:]],close=True)
    p=fb.convert_to_shape(); p.fill.solid(); p.fill.fore_color.rgb=RGBColor.from_string(fill); p.line.color.rgb=RGBColor.from_string('404040'); p.line.width=Pt(1.25); p.shadow.inherit=False
def f_lish(s):
    # לפי קנה מידה: 1 אמה = k נקודות. מזרח מימין. Y = מרחק מן החומה המזרחית, X = מצפון (+) לדרום (-)
    k=1.62; px=lambda Y:932-(Y-132)*k; py=lambda X:232-X*k
    def R(Y0,Y1,X0,X1,t='',f=None,size=11,**kw): return box(s,px(max(Y0,Y1)),py(max(X0,X1)),abs(Y1-Y0)*k,abs(X1-X0)*k,t,f,size=size,**kw)
    R(194,306,-56,56,'',W); R(200,300,-50,50,'עזרת ישראל\n100 על 100','FFFFFF',13)
    R(300,320,-50,50,'','E8E8E8'); R(320,400,-35,35,'ההיכל,\nקדש הקדשים\nוהתאים',B,13)
    for a in (1,-1):
        n='צפונית' if a>0 else 'דרומית'
        poly(s,[(px(310),py(55*a)),(px(310),py(105*a)),(px(360),py(105*a)),(px(410),py(55*a))],'',Y)
        tb(s,px(372),py(80*a)-19,62*k,38,f'לשכה {n}\nמערבית',12)
        R(134,184,55*a,105*a,f'לשכה {n}\nמזרחית\n50 על 50',O,12)
        o=py(105*a)-(18 if a>0 else 0); tb(s,px(360),o,50*k,18,'50',12)
        tb(s,px(410),py(55*a)-(18 if a>0 else 0),50*k,18,'100',12)
        for y0 in (300,184): R(y0,y0+10,56*a,105*a,'','CFE8D5',line=None)
        q=py(112*a)-(16 if a>0 else -2)
        tb(s,px(305)-45,q,90,16,'הדרך, 10 אמות',11,color='156082'); tb(s,px(189)-45,q,90,16,'הדרך, 10 אמות',11,color='156082')
        tb(s,px(398),py(45*a)-8,74*k,16,'ריווח 20 אמה',11,color='606060')
    tb(s,480,py(-112)+22,455,20,'צהוב: אכילת קדשי קדשים; כתום: הנחת הבגדים; ירוק: הדרך',12,color='606060')
    compass(s,px(152)-22,py(0)-24)
def f_har(s):
    x=560;y=80
    box(s,x,y,320,320,'',Y,lw=3); box(s,x+95,y+95,130,130,'המקדש',B,size=18)
    for a,b,r in ((x+110,y+6,0),(x+110,y+290,0),(x-30,y+148,270),(x+250,y+148,90)): tb(s,a,b,100,24,'500 קנים',15,rot=r)
    tb(s,x-40,y+335,400,26,'500 קנים = 3,000 אמה לכל רוח',17,color='156082',bold=True)
def f_altar(s):
    c=715;y=400;k=26
    lv=[(16,2,'היסוד – 2 אמות',G),(14,4,'עד הסובב – 4 אמות',B),(12,3,'ההראל – 3 אמות',Y)]
    yy=y
    for w,h,t,f in lv:
        yy-=h*k; box(s,c-w*11.5,yy,w*23,h*k,t,f,size=16)
    ys=y-6*k
    for sx in (c-14*11.5-11.5,c+14*11.5): box(s,sx,ys,11.5,8,'',O,lw=.75)
    tb(s,c+14*11.5+2,ys-32,66,30,'הגבול\nחצי אמה',11)
    for sx in (c-12*11.5,c+12*11.5-23): box(s,sx,yy-k,23,k,'',O)
    tb(s,c-90,yy-k-2,180,26,'הקרנות – אמה אחת',14)
    line(s,c-215,y,c-215,yy-k,'404040',1.5); tb(s,c-240,yy+110,24,60,'10 אמות',14,rot=270,wrap=False)
    tb(s,500,420,430,40,'2 + 4 + 3 + 1 = 10',20,bold=True)
def f_top(s):
    x=590;y=70
    box(s,x,y,280,280,'',B); box(s,x+20,y+20,240,240,'',Y); box(s,x+140,y+282,100,98,'הכבש\n(בדרום, נוטה\nלמזרח)',G,size=13)
    tb(s,x+30,y+100,220,60,'האריאל\n12 על 12',20); tb(s,x+60,y-1,160,20,'הסובב 14 על 14',13)
    compass(s,888,180)
    tb(s,560,456,340,20,'',11)
def f_miluim(s):
    table(s,480,90,460,[['היום','הקרבן'],['היום הראשון','פר בן בקר לחטאת, ונשרף מחוץ למקדש'],['שבעת הימים','בכל יום: שעיר עזים לחטאת,\nופר ואיל תמימים לעולה'],['אחריהם (״מיום השמיני והלאה״)','עולות ושלמים של כל ישראל']],[.36,.64],15,52)
    tb(s,480,320,460,70,'לביאור הגר״א היום הראשון אינו מן המניין, ואחריו מונים שבעה ימים.',15,'r','156082')
def f_korb(s):
    table(s,470,70,475,[['','ביחזקאל','בתורה (במדבר כח)'],['שבת','שישה כבשים ואיל','שני כבשים'],['ראש חודש','פר, שישה כבשים ואיל','שני פרים, איל\nושבעה כבשים'],['מנחה לפר ולאיל','איפה לכל אחד','לפר שלושה עשרונים,\nלאיל שני עשרונים'],['מנחה לכבש','״מתת ידו״','עשרון'],['שמן','הין לאיפה','לפר חצי ההין, לאיל\nשלישית, לכבש רביעית']],[.22,.36,.42],13,46)
    tb(s,470,362,475,84,'רש״י: בא ללמד שאינם מעכבים זה את זה, ואם לא מצא שבעה כבשים יביא שישה.\nמצודות: אלו קרבנות מיוחדים לימי המילואים, מלבד קרבנות החובה.',14,'r','156082')
def f_gates(s):
    x=580;y=100
    box(s,x,y,280,260,'העזרה',"F7F7F7",size=18,lw=3)
    box(s,x+110,y-10,60,20,'צפון',Y,size=12);box(s,x+110,y+250,60,20,'דרום',Y,size=12);box(s,x+262,y+105,36,50,'מזרח',O,size=11)
    line(s,x+95,y-30,x+95,y+290,'156082',3,True); line(s,x+185,y+290,x+185,y-30,'156082',3,True)
    line(s,x+330,y+120,x+215,y+120,'E97132',3,True); line(s,x+215,y+142,x+330,y+142,'E97132',3,True)
    tb(s,x-60,y+310,400,24,'כחול: הדרך ברגלים – נכנס משער אחד ויוצא שכנגדו',14,color='156082')
    tb(s,x-60,y+334,400,24,'כתום: דרך הנשיא בשבת ובראש חודש – בשער אחד',14,color='C04F15')
def f_corners(s):
    x=560;y=80
    box(s,x,y,340,300,'החצר החיצונה',"F7F7F7",size=18,lw=3)
    for a in (x,x+340-88):
        for b in (y,y+300-66): box(s,a,b,88,66,'40 על 30',O,size=14)
    tb(s,x-30,y+310,400,40,'ארבע חצרות קטנות בלי קירוי, לבישול הקדשים',16,color='156082',bold=True)
def f_river(s):
    x=510;y=120;L=[('מי אפסים','עד הקרסוליים',14),('מי ברכים','עד הברכיים',42),('מי מתנים','עד המותניים',80),('מי שחו','נחל אשר לא יעבר',140)]
    box(s,x-20,y-34,440,2,'',W,line=None)
    for i,(a,b,h) in enumerate(L):
        xx=x+300-i*100
        box(s,xx,y,100,h,'', '9CC7DB',line='9CC7DB'); tb(s,xx,y+h+4,100,20,a,15,bold=True); tb(s,xx,y+h+24,100,18,b,11); tb(s,xx,y-28,100,20,'1,000 אמה',12)
    tb(s,x-20,y+230,440,46,'בכל אלף אמה הולך הנחל ומעמיק, ארבעת אלפים אמה בסך הכול',16,color='156082',bold=True)
    tb(s,x+320,y-56,90,20,'מן המקדש',11)
def f_borders(s):
    table(s,470,90,475,[['הרוח','הגבול'],['צפון','מן הים הגדול, דרך חתלון, צדדה, חמת, ברותה וסברים, עד חצר עינן שבגבול דמשק'],['מזרח','הירדן, מגבול הצפון ועד ים המלח'],['דרום','מתמר, מי מריבות קדש, נחל מצרים, עד הים הגדול'],['מערב','הים הגדול, עד נוכח לבוא חמת']],[.17,.83],16,58)
def f_tribes(s):
    x=600;y=24;h=33
    n=['דן','אשר','נפתלי','מנשה','אפרים','ראובן','יהודה',None,'בנימין','שמעון','יששכר','זבולון','גד']
    yy=y
    for i,t in enumerate(n):
        if t: box(s,x,yy,260,h,t,B if i%2 else 'EAF3F7',size=15); yy+=h
        else: box(s,x,yy,260,h+12,'התרומה: המקדש והעיר',O,size=15,bold=True); yy+=h+12
    tb(s,x+262,y,70,20,'צפון',13);tb(s,x+262,yy-20,70,20,'דרום',13)
    tb(s,x-110,y+180,108,40,'מערב:\nהים הגדול',13);tb(s,x+262,y+180,70,20,'מזרח',13)
    tb(s,x-80,yy+6,420,20,'רוחב כל חלק: 25,000 קנים',14,color='156082',bold=True)
def f_teruma(s):
    x=585;y=80;k=.0104*1
    w=25000*k;
    a,b,c=(10000*k,10000*k,5000*k)
    box(s,x,y,w,a,'',Y); tb(s,x,y+4,w,22,'הכהנים',16); box(s,x+w/2-13,y+a/2-8,26,26,'',B); tb(s,x+w/2+14,y+a/2-6,80,20,'המקדש',12)
    box(s,x,y+a,w,b,'הלויים',G,size=16); box(s,x,y+a+b,w,c,'',"FFFFFF"); box(s,x+w/2-26,y+a+b,52,c,'העיר',O,size=14)
    tb(s,x,y+a+b+6,w/2-28,38,'תבואה לעובדי העיר',11); tb(s,x+w/2+28,y+a+b+6,w/2-28,38,'תבואה לעובדי העיר',11)
    box(s,x-100,y,98,a+b+c,'הנשיא\n(עד הים)',B,size=14); box(s,x+w+2,y,98-10,a+b+c,'הנשיא\n(עד גבול\nהמזרח)',B,size=14)
    tb(s,x,y-28,w,24,'25,000 קנים',15,bold=True)
    tb(s,x+w-62,y+a-20,60,18,'10,000',11);tb(s,x+w-62,y+a+b-20,60,18,'10,000',11);tb(s,x,y+a+b+c-18,50,16,'5,000',11)
    tb(s,x-100,y+a+b+c+10,460,44,'המקדש, הכהנים, הלויים והעיר באמצע, וחלק הנשיא משני צדדיהם',14,color='156082')
def f_city(s):
    x=600;y=90
    box(s,x,y,250,250,'',"FFFFFF",lw=2); box(s,x+28,y+28,194,194,'העיר\n4,500 על 4,500\nקנים',O,size=18)
    tb(s,x,y+3,250,22,'מגרש 250',13);tb(s,x,y+225,250,22,'מגרש 250',13);tb(s,x-24,y+114,76,22,'250',13);tb(s,x+198,y+114,76,22,'250',13)
    tb(s,x-80,y+262,410,26,'250 + 4,500 + 250 = 5,000',18,bold=True)
def f_shearim(s):
    x=600;y=95
    box(s,x,y,240,240,'העיר\nה׳ שמה',O,size=22,lw=3)
    N=['לוי','יהודה','ראובן'];E=['יוסף','בנימין','דן'];D=['זבולון','יששכר','שמעון'];M=['גד','אשר','נפתלי']
    for i in range(3):
        box(s,x+6+i*78,y-32,72,28,N[i],Y,size=14); box(s,x+6+i*78,y+244,72,28,D[i],Y,size=14)
        box(s,x+244,y+12+i*76,68,28,E[i],Y,size=14); box(s,x-72,y+12+i*76,68,28,M[i],Y,size=14)
    tb(s,x+80,y-56,80,20,'צפון',13);tb(s,x+80,y+274,80,20,'דרום',13);tb(s,x+312,y+110,46,20,'מזרח',13);tb(s,x-118,y+110,46,20,'מערב',13)
# ---------- text
def runs(ref,gl):
    c,v=ref.split(':'); t=T[(c,v)].replace('׀ ','׀ '); toks=t.split(' '); ins={}
    for a,g in gl:
        a,_,n=a.partition('#'); n=int(n or 1); k=0
        for i,w in enumerate(toks):
            ps=[re.sub('[^א-ת]','',plain(x)) for x in re.split('־',w)]
            if '(' in w: continue
            if ps[-1]==a or ''.join(ps)==a:
                k+=1
                if k==n: break
        else: raise Exception(f'{ref} {a}#{n} not found: {plain(t)}')
        if i+1<len(toks) and toks[i+1].startswith('('): i+=1
        assert i not in ins,(ref,a); ins[i]=g
    out=[(f'({v}) ',0)];cur=[]
    for i,w in enumerate(toks):
        if i in ins:
            cur.append(w); out.append((' '.join(cur)+' ',0)); cur=[]; out.append((ins[i]+' ',1))
        else: cur.append(w)
    if cur: out.append((' '.join(cur),0))
    return out
def est(par,size,w,gs):
    x=0
    for t,g in par: x+=len(plain(t))*(gs if g else size)*0.50
    return max(1,math.ceil(x/w*1.04))
def body(s,pars,note,src,fig):
    full=fig is None; x,w=(40,880) if full else (24,436); H=452 if not note else 452-(44 if full else 66)
    for size in range(32,13,-1):
        gs=max(12,size-4); h=sum(est(p,size,w-12,gs)*size*1.36 for p in pars)+(len(pars)-1)*size*.4
        if h<=H: break
    f=tb(s,x,18,w,H,'',size,'r',anchor=MSO_ANCHOR.MIDDLE).text_frame
    for i,p in enumerate(pars):
        q=f.paragraphs[0] if i==0 else f.add_paragraph(); rtl(q)
        for r in list(q.runs): q._p.remove(r._r)
        q.space_after=Pt(size*.4)
        for t,g in p:
            r=q.add_run(); r.text=t
            font(r,None if g else VIL,gs if g else size,'acc' if g else None)
    if note: tb(s,x,18+H+2,w,40 if full else 62,note,16 if full else 12,'r','156082',anchor=MSO_ANCHOR.TOP)
    return size
def srcline(s,src): tb(s,24,506,912,20,'הביאור על פי: '+src,11,'l','7F7F7F')
def section(anchor,title):
    s=prs.slides.add_slide(LAY); place(anchor); t=s.shapes.title
    t.left,t.top,t.width,t.height=Pt(66),Pt(200),Pt(828),Pt(104); t.text_frame.text=title; p=t.text_frame.paragraphs[0]; rtl(p,'ctr'); font(p.runs[0])
    return s
def pic(anchor,f,cap):
    from PIL import Image
    s=prs.slides.add_slide(LAY); place(anchor); s.shapes.title._element.getparent().remove(s.shapes.title._element)
    p=f'pics/{f}.jpg'; W,H=Image.open(p).size; k=min(880/W,440/H); w,h=W*k,H*k
    s.shapes.add_picture(p,Pt((960-w)/2),Pt(14+(440-h)/2),Pt(w),Pt(h))
    tb(s,40,458,880,34,cap,20,'ctr','156082')
    tb(s,24,506,912,20,'הדמיה לפי המידות שבפסוקים ובשרטוטים. הגבהים שלא נתפרשו הם השערה' if f in ('courts','facade','altar') else 'הדמיה להמחשה בלבד, אינה לפי קנה מידה מדויק',11,'l','7F7F7F')
    s.notes_slide.notes_text_frame.text='שקופית חדשה ('+('הדמיה ממודל תלת-ממדי' if f in ('courts','facade','altar') else 'תמונה שנוצרה ב-ChatGPT')+').'
blocks=[];cur=None
for l in open('content.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@section'):
        a,t=l[9:].split(' | '); blocks.append(('sec',int(a),t)); cur=None
    elif l.startswith('@pic'):
        a,f,c=re.match(r'@pic (\d+) \| file=(\S+) \| cap=(.*)',l).groups(); blocks.append(('pic',int(a),f,c)); cur=None
    elif l.startswith('@'):
        kind,a=l[1:].split(' ')[:2]; o=dict(re.findall(r'(fig|src|note)=(.*?)(?= \| |$)',l)); cur=(kind,int(a),o,[]); blocks.append(cur)
    elif l.strip():
        ps=[x.strip() for x in l.split('|')]; cur[3].append((ps[0],[tuple(y.strip() for y in x.split('=')) for x in ps[1:]]))
new=0;seen=[]
for b in blocks:
    if b[0]=='sec': section(b[1],b[2]); new+=1; continue
    if b[0]=='pic': pic(*b[1:]); new+=1; continue
    kind,a,o,vs=b
    if kind=='fill':
        s=orig[a-1]
        for sh in list(s.shapes):
            if sh.is_placeholder and sh.placeholder_format.type!=1 and sh!=s.shapes.title: sh._element.getparent().remove(sh._element)
    else:
        s=prs.slides.add_slide(LAY); place(a); s.shapes.title._element.getparent().remove(s.shapes.title._element); new+=1
        z=body(s,[runs(*v) for v in vs],o.get('note'),o['src'],o.get('fig')); seen+=[v[0] for v in vs]; print(vs[0][0],vs[-1][0],'size',z)
        s.notes_slide.notes_text_frame.text='שקופית חדשה (השלמה).'
    if o.get('fig'): globals()['f_'+o['fig']](s)
    srcline(s,o['src'])
import collections
cnt=collections.Counter(seen); assert max(cnt.values())==1,[k for k in cnt if cnt[k]>1]
have={'מ':set()}
for c in 'מא מב מג מד מו מז מח'.split():
    miss=[v for (cc,v) in T if cc==c and f'{c}:{v}' not in cnt]; print(c,'missing',miss)
exec(open('fixes.py',encoding='utf8').read())
prs.save('/home/claude/rose/out.pptx'); print('new',new,'total',len(prs.slides))
