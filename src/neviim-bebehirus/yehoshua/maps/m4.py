from common import *
W,H=680,430
s=box(0,0,W,H,fill=LAND,stroke='none',rx=0)
def mount(cx,top,name,sub,col):
    return f'<path d="M{cx-150},{top+105} Q{cx-70},{top-25} {cx},{top} Q{cx+70},{top-25} {cx+150},{top+105} z" fill="#e9dfc4" stroke="#b9a777" stroke-width="1.5"/>'+T(cx,top+45,name,17,col,700)+T(cx,top+64,sub,10.5,'#555')
# Eival north (top), Gerizim south (bottom, drawn inverted)
s+=mount(340,22,'הר עיבל','המזבח והאבנים (ח, ל–לב)',NAVY)
s+=f'<g transform="translate(0,{H}) scale(1,-1)">'+f'<path d="M190,127 Q270,-3 340,22 Q410,-3 490,127 z" fill="#e9dfc4" stroke="#b9a777" stroke-width="1.5"/>'+'</g>'
s+=T(340,H-52,'הר גריזים',17,NAVY,700)
# tribes rows
def row(y,names,col,title):
    o=T(340,y-22,title,11.5,col,700)
    n=len(names);w=92;gap=8;x0=340+(n*w+(n-1)*gap)/2
    for i,nm in enumerate(names):
        x=x0-i*(w+gap)-w
        o+=box(x,y-13,w,26,fill='#fff',stroke=col,sw=1.5)+T(x+w/2,y+5,nm,12,col,700)
    return o
s+=row(165,['ראובן','גד','אשר','זבולון','דן','נפתלי'],RED,'"והחציו אל מול הר עיבל" – שישה שבטים')
s+=row(292,['שמעון','לוי','יהודה','יששכר','יוסף','בנימין'],GREEN,'"חציו אל מול הר גרזים" – שישה שבטים')
# center
s+=box(215,196,250,52,fill=GOLD,stroke=NAVY,sw=1.5)
s+=T(340,217,'ארון ברית ה׳',13.5,'#fff',700)+T(340,236,'והכוהנים הלויים נושאי הארון, באמצע',10.5,'#fff')
s+=T(92,217,'"וכל ישראל… עמדים',10,'#555')+T(92,231,'מזה ומזה לארון"',10,'#555')+T(92,245,'(ח, לג)',9.5,'#777')
s+=compass(640,60)
html=block('המעמד בהר גריזים ובהר עיבל','יהושע ח, ל–לה · תרשים סדר העמידה',W,H,s,'שמות השבטים שבכל צד – כמפורש בתורה (דברים כז, יב–יג). תחילה נאמרה הברכה ואחר כך הקללה (ח, לג), ואחר כך קרא יהושע את דברי התורה (ח, לד). ולוי נמנה בהר גריזים אף שהכוהנים והלויים באמצע – רד״ק: "זקני כהונה ולויה למטה והשאר למעלה".')
save('m4_gerizim',html)
