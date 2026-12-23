from common import *
W,H=680,470
s=box(0,0,W,H,fill=LAND,stroke='none',rx=0)
# Ai center
ax,ay=380,250
s+=f'<circle cx="{ax}" cy="{ay}" r="34" fill="#fff" stroke="{NAVY}" stroke-width="4"/>'+T(ax,ay+5,'העי',16,NAVY,700)
# Beit El west (left)
s+=f'<circle cx="70" cy="{ay}" r="28" fill="#fff" stroke="{NAVY}" stroke-width="2"/>'+T(70,ay+4,'בית אל',12,NAVY,700)
s+=T(70,ay+48,'"מים לעי" (ח, ט)',9.5,'#555')
# valley north
s+=f'<path d="M250,150 q65,26 130,0 q65,-26 130,0" fill="none" stroke="#8a7a4a" stroke-width="10" opacity=".35"/>'
s+=T(545,140,'הגיא',11.5,'#6b5a2a',700)+T(545,154,'(ח, יא)',9.5,'#777')
# camp north
s+=box(285,40,190,70,fill='#fff',stroke=RED,sw=2)
s+=T(380,62,'מחנה ישראל',13.5,RED,700)+T(380,79,'יהושע וכל עם המלחמה',10.5,'#333')+T(380,95,'"מצפון לעי" (ח, יא)',10.5,'#333')
# ambush 1
s+=box(120,196,118,60,fill='#fff',stroke=GREEN,sw=2)
s+=T(179,216,'האורב הראשון',11.5,GREEN,700)+T(179,231,'שלושים אלף',10,'#333')+T(179,246,'(ח, ג; ח, ט)',9.5,'#777')
# ambush 2 closer
s+=box(250,272,92,60,fill='#fff',stroke=GREEN,sw=2)
s+=T(296,292,'האורב השני',11,GREEN,700)+T(296,307,'כחמשת אלפים,',9.5,'#333')+T(296,321,'קרוב יותר (ח, יב)',9.5,'#333')
# steps
# 1 approach
s+=arrow(380,112,380,205,RED,2.5)
s+=lab(418,170,'1',12,'#fff',700,bg=RED)
# 2 flight toward wilderness (east)
s+=path('M405,205 C470,190 540,215 630,265',RED,2.5,dash='7,4')
s+=lab(520,196,'2',12,'#fff',700,bg=RED)
s+=T(600,300,'"דרך המדבר"',11.5,RED,700)+T(600,315,'(ח, טו)',9.5,'#777')
# 3 Ai men pursue
s+=path('M416,262 C470,262 530,280 600,285',NAVY,2.5)
s+=lab(500,286,'3',12,'#fff',700,bg=NAVY)
# 4 ambush enters city
s+=arrow(240,235,343,246,GREEN,2.5)
s+=arrow(344,290,362,275,GREEN,2.5)
s+=lab(300,228,'4',12,'#fff',700,bg=GREEN)
# 5 Israel turns back
s+=path('M610,330 C540,345 470,320 412,275',RED,2.5)
s+=lab(520,352,'5',12,'#fff',700,bg=RED)
# legend
s+=box(20,372,640,88,fill='#fff',stroke=NAVY)
L=[('1',RED,'ישראל ניגשים אל העיר מצפון (ח, יא)'),('2',RED,'ישראל מראים עצמם מוכים ונסים דרך המדבר (ח, טו)'),('3',NAVY,'אנשי העי רודפים אחריהם, ומשאירים את העיר פתוחה (ח, טז–יז)'),('4',GREEN,'יהושע נוטה בכידון, והאורב נכנס ומצית את העיר (ח, יח–יט)'),('5',RED,'ישראל חוזרים, ואנשי העי נמצאים באמצע (ח, כא–כב)')]
for i,(n,c,t) in enumerate(L):
    col=0 if i<3 else 1;row=i if i<3 else i-3
    x=640-col*325;y=394+row*22
    s+=lab(x,y,n,11,'#fff',700,bg=c)+T(x-16,y,t,10.5,'#222',anchor='start')
s+=compass(40,60)
html=block('מלחמת העי','יהושע ח · תרשים שלא לפי קנה מידה',W,H,s,'שני האורבים "בין בית אל ובין העי, מים לעי" – כרש״י ומצודת דוד. כיוון המנוסה אל המדבר אינו מפורש בכתוב, והוא מסומן כאן להמחשה בלבד.')
save('m3_ai',html)
