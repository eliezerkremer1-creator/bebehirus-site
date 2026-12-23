import re,sys
sys.path.insert(0,'.')
from gen import prep,split,T
i=T.index('<h2>חלק שביעי חלק הכינויים א</h2>')
L=[x.strip() for x in T[i+1:] if x.strip()]
out=['CH p7|חלק שביעי|בבאור קצת הכנויים בקצרה','## k1|ערכי הכינויים','B: מה יש בחלק הזה',
'P בחלק השישי למדנו את ההקדמות. בחלק השביעי, האחרון, הרמ"ק מונה בקצרה את הכינויים: מילים שבלשון המקרא וחכמינו, ולאיזו ספירה כל אחת רומזת. הכינויים מסודרים לפי סדר האותיות. הרמ"ק כותב שזו רק "התחלה קלה", והביאור הארוך הוא בספר הפרדס, בשער ערכי הכינויים (שער כג).',
'P כשכמה מילים רומזות לאותה ספירה, הן כתובות יחד בשורה אחת.','/B','# פתיחת החלק']
for s in split(prep(L[0],[])): out.append(s)
pend=[]
SPECIAL=('יד הגדולה','נגע קליפה')
for l in L[1:]:
    l=prep(l,[])
    if l.startswith('אות חית חבוש'): out.append('# אות חית'); l=l[len('אות חית '):]
    if re.match(r"^אות \S+:?$",l):
        out.append('# אות '+l[4:].rstrip(':').rstrip("'")); continue
    if l.startswith('יהי כבוד'): out.append('# סיום'); out.append('@@תהלים קד, לא :: '+l); continue
    body=l.rstrip(':').strip()
    if ' - ' in body:
        t,m=body.split(' - ',1); terms=pend+[t.strip()]; pend=[]
        out.append('<b>'+', '.join(terms)+'</b> – '+m.strip()+'.')
    elif body=='נגע קליפה': out.append('<b>נגע</b> – קליפה.')
    elif body in SPECIAL or '.' in body or ',' in body: out.append(body+'.')
    else: pend.append(body)
assert not pend,pend
out+=['B: סיום הספר','P בזה נשלם ספר אור נערב: שבעה חלקים. הרחקת הנזק מן המתרחקים מן החכמה; החיוב ללמוד אותה; אופן הלימוד וזמנו; מעלותיה; סגולותיה; ההקדמות שצריך המתחיל; והכינויים. ומכאן ילך המעיין אל ספר הפרדס.','/B']
open('g6.txt','w',encoding='utf8').write('\n'.join(out)); print(len(out))
