from common import *
W,H=680,400
s=box(0,0,W,H,fill=LAND,stroke='none',rx=0)
cx,cy=340,205
# city
s+=f'<circle cx="{cx}" cy="{cy}" r="62" fill="#fff" stroke="{NAVY}" stroke-width="5"/>'
s+=T(cx,cy-8,'יריחו',17,NAVY,700)+T(cx,cy+10,'"סגרת ומסגרת"',10.5,'#555')+T(cx,cy+24,'(ו, א)',9.5,'#777')
# circuit path
s+=f'<ellipse cx="{cx}" cy="{cy}" rx="235" ry="150" fill="none" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="7,5"/>'
# procession along top arc, moving right-to-left (direction arrow)
import math
items=[('החלוץ','בני ראובן, גד','וחצי מנשה',NAVY),('שבעה כוהנים','בשבעה שופרות','היובלים',GOLD),('ארון ה׳','נשוא בידי','הכוהנים',RED),('המאסף','שבט דן,','ההולך אחרון',GREEN)]
angs=[205,245,295,335]  # degrees, drawn on top half (svg y down => use negative sin)
for (a,b,c,col),ang in zip(items,angs):
    r=math.radians(ang);x=cx+235*math.cos(r);y=cy+150*math.sin(r)
    s+=box(x-58,y-30,116,60,fill='#fff',stroke=col,sw=2)
    s+=T(x,y-11,a,12.5,col,700)+T(x,y+5,b,10,'#333')+T(x,y+19,c,10,'#333')
# order arrows between boxes (head = chalutz at left)
s+=T(cx,22,'סדר ההולכים (ו, ח–ט)',12,NAVY,700)
s+=arrow(420,118,260,118,NAVY,1.5)
s+=T(cx,112,'כיוון ההליכה',9.5,'#555')
# bottom text boxes
s+=box(70,318,250,66,fill='#fff',stroke=NAVY)
s+=T(195,338,'ששת הימים הראשונים',12,NAVY,700)
s+=T(195,355,'הקפה אחת בכל יום, והכוהנים תוקעים;',10.5,'#333')
s+=T(195,371,'העם שותקים (ו, י)',10.5,'#333')
s+=box(360,318,250,66,fill='#fff',stroke=RED)
s+=T(485,338,'היום השביעי',12,RED,700)
s+=T(485,355,'שבע הקפות; בתקיעה הארוכה הריעו העם,',10.5,'#333')
s+=T(485,371,'ונפלה החומה שכנגד המחנה (ו, כ – רד״ק)',10.5,'#333')
html=block('הקפת יריחו','יהושע ו · תרשים סדר ההולכים סביב העיר',W,H,s,'החלוץ והמאסף – כמו שנתבאר בפסוקים ז וט. מקום העומדים על הקו אינו מדויק; התרשים מראה רק את הסדר.')
save('m2_yericho',html)
