import json,re
MK='[֑-ׇ]'
st=lambda x:re.sub(MK,'',x)
S=json.load(open('sec9.json')); out=[]
for t,x in S:
    if isinstance(x,str):
        if t=='small' and 'רצה במנוחתנו' in st(x): continue
        if t=='note' and x.strip() in (':','.'): continue
        if 'רצה' in st(x) and 'במנוחתנו' in st(x):
            x=re.sub(r'\s*\((?:[^()]*)\)\s*$',lambda m: '' if 'במנוחתנו' in st(m.group(0)) else m.group(0),x).rstrip()
    out.append([t,x])
# merge "אלהינו ואלהי אבותינו." + "מלך רחמן"
o2=[]
for t,x in out:
    if o2 and isinstance(x,str) and st(x).startswith('מלך רחמן') and st(o2[-1][1]).strip() in ('אלהינו ואלהי אבותינו.','אלהינו ואלהי אבותינו'):
        o2[-1]=[t,o2[-1][1].rstrip(' .')+' '+x]; continue
    o2.append([t,x])
# Maoz tzur last stanza per IY
import unicodedata as u
N=lambda s:u.normalize('NFD',s)
new=[N('חֲשׂוֹף זְרוֹעַ קָדְשֶׁךָ וְקָרֵב קֵץ הַיְשׁוּעָה.'),N('עֲשֵׂה נָא לְמַעַן שְׁמֶךָ לִהְיוֹת לָנוּ תְּשׁוּעָה.'),N('כִּי אָרְכָה לָנוּ הַיְשׁוּעָה וְאֵין קֵץ לִימֵי הָרָעָה.'),N('מְחֵה פֶשַׁע וְגַם רֶשַׁע הָקֵם לָנוּ רוֹעָה שִׁבְעָה.')]
for i,(t,x) in enumerate(o2):
    if isinstance(x,str) and st(x).startswith('חשוף זרוע'):
        for k in range(4): o2[i+k]=[o2[i+k][0],new[k]]
        break
json.dump(o2,open('sec9.json','w'),ensure_ascii=False)
S=json.load(open('sec9.json'))
for i in range(1,len(S)-1):
    if S[i]==['h','ברכת כהנים'] and S[i+1]==['note','בחזרת הש"ץ אומר הש"ץ:'] and i>100 and i<200:
        S[i+1]=['note','בחזרת הש"ץ של שחרית (ולא במנחה) אומר הש"ץ:']
json.dump(S,open('sec9.json','w'),ensure_ascii=False)
# tal/geshem: IY prints only from "אלהינו ואלהי אבותינו" (pp. 497-498)
S=json.load(open('sec9.json')); out=[]; skip=False
for t,x in S:
    if t=='h' and x in ('תפלת טל','תפלת גשם'):
        out.append([t,x]); out.append(['note','בחזרת הש"ץ של מוסף, אחר "מחיה מתים אתה רב להושיע", הש"ץ פותח הארון ואומר (באישי ישראל נדפס רק מ"אלהינו ואלהי אבותינו", בלי הפיוטים "בדעתו" / "אף ברי" ו"תהומות" / "יטריח"):']); skip=True; continue
    if skip:
        if st(x).strip(' :')=='אלהינו ואלהי אבותינו': skip=False
        else: continue
    if t=='t' and st(x).startswith('חזן - '): x=x.replace('חזן - ','')
    if t=='note' and x=='מכלכל חיים וכו\':': x='וסוגרין הארון. ואומרים "מכלכל חיים" וכו׳.'
    out.append([t,x])
json.dump(out,open('sec9.json','w'),ensure_ascii=False)
