# תיקוני הרב (ר' אפרים זילברמן) על החלק הראשון – כ"ד כסלו? (טבת) תשפ"ז
import json,re
S=lambda x: re.sub('[\u0591-\u05C7]','',x)
def load(i): return json.load(open(f'sec{i}.json'))
def save(i,D): json.dump(D,open(f'sec{i}.json','w'),ensure_ascii=False)
# 1. תפילין של ראש: מברכים רק אם הפסיק
D=load(2)
for k,(t,x) in enumerate(D):
    if t=='note' and x.startswith('ואחר כך יניח תפילין של ראש'):
        D[k][1]='ואחר כך יניח תפילין של ראש. אם סח בין תפילין של יד לתפילין של ראש, מברך על תפילין של ראש "על מצות תפילין" (מעשה רב סי׳ כב: "סח מברך שתים, לא סח מברך אחת"):'
        if D[k+1][0]=='t' and 'על מצות תפלין' in S(D[k+1][1]): D[k+1][0]='small'
save(2,D)
# 2. "כי שם ה' אקרא" לפני מנחה – אינו באזור אליהו
for i in (4,6):
    D=load(i); D=[e for e in D if not (e[0]=='note' and 'למנחה' in e[1] and 'כי שם' in S(e[1]))]; save(i,D)
# 3. ולמלשינים -> ולמשומדים (הוראת הרב)
for i in range(1,12):
    D=load(i); ch=False
    for e in D:
        if isinstance(e[1],str) and 'וְלַמַּלְשִׁינִים' in e[1]:
            e[1]=e[1].replace('וְלַמַּלְשִׁינִים','וְלַמְשֻׁמָּדִים'); ch=True
    if ch: save(i,D)
# 4. "יהי רצון" של ברכת כהנים – לכהנים בלבד, בהוראה ברורה ובאותיות קטנות
for i in range(1,12):
    D=load(i); ch=False
    for k,(t,x) in enumerate(D):
        if t=='note' and (x.startswith('לפני נשיאת כפיים אומרים הכהנים') or x.startswith('הכהנים')) and k+1<len(D) and 'שתהא הברכה הזאת' in S(D[k+1][1]):
            D[k][1]='כשעוקרים הכהנים רגליהם לעלות לדוכן אומרים, ומאריכים בתפלה זו עד שיכלה אמן של הודאה מפי הצבור (שו"ע או"ח סי׳ קכח ס"ט, מסוטה לט ע"א):'
            if D[k+1][0]=='t' and 'שתהא הברכה הזאת' in S(D[k+1][1]): D[k+1][0]='small'
            ch=True
    if ch: save(i,D)
# 5. קבלת תענית – יש אומרים בשמע קולנו
D=load(6)
for e in D:
    if e[0]=='note' and e[1].startswith('במנחה של ערב התענית'):
        e[1]='במנחה של ערב התענית, קודם "יהיו לרצון" שבסוף התפלה. ויש אומרים שמקבלה בשומע תפלה:'
save(6,D)
# 6. "ושבחך" בסגול, כמעשה רב סי׳ מח ודיוקים (אזור אליהו כתב בחטף פתח על פי הסכמת הגר"ח) – הוראת הרב
for i in range(1,12):
    D=load(i); ch=False
    for e in D:
        if isinstance(e[1],str) and 'וְשִׁבְחֲךָ' in e[1]:
            e[1]=e[1].replace('וְשִׁבְחֲךָ','וְשִׁבְחֶךָ'); ch=True
    if ch: save(i,D)
