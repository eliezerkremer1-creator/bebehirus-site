# תיקוני הרב – סבב שני (כ"ד טבת? תשפ"ז)
import json,re
S=lambda x: re.sub('[\u0591-\u05C7]','',x)
def load(i): return json.load(open(f'sec{i}.json'))
def save(i,D): json.dump(D,open(f'sec{i}.json','w'),ensure_ascii=False)
# 1. "כי שם ה' אקרא" – אין אומרים כלל, גם לא לפני מוסף
for i in range(1,12):
    D=load(i); n=len(D)
    D=[e for e in D if not (isinstance(e[1],str) and S(e[1]).strip().startswith('כי שם יהוה אקרא הבו גדל'))]
    if len(D)!=n: save(i,D)
# 2. ברכת המינים כנוסח אשכנז שקודם הצנזורה (כלשון המהר"ל בבאר הגולה, באר ז)
BM='וְלַמְשֻׁמָּדִים אַל תְּהִי תִקְוָה וְכָל הַמִּינִים כְּרֶגַע יֹאבֵדוּ וְכָל אוֹיְבֵי עַמְּךָ מְהֵרָה יִכָּרֵתוּ וּמַלְכוּת זָדוֹן מְהֵרָה תְעַקֵּר וּתְשַׁבֵּר וּתְמַגֵּר וְתַכְנִיעֵם בִּמְהֵרָה בְיָמֵינוּ:'
for i in range(1,12):
    D=load(i); ch=False
    for e in D:
        if isinstance(e[1],str) and S(e[1]).startswith('ולמשמדים אל תהי תקוה'):
            k=e[1].find('בָּרוּךְ אַתָּה')
            e[1]=BM+' '+e[1][k:]; ch=True
    if ch: save(i,D)
# 3. "וּשְׁבָחֲךָ" (ולא וְשִׁבְחֶךָ / וְשִׁבְחֲךָ)
for i in range(1,12):
    D=load(i); ch=False
    for e in D:
        if isinstance(e[1],str):
            for w in ('וְשִׁבְחֶךָ','וְשִׁבְחֲךָ'):
                if w in e[1]: e[1]=e[1].replace(w,'וּשְׁבָחֲךָ'); ch=True
    if ch: save(i,D)
# 4. קבלת תענית – בלשון השו"ע (או"ח סי׳ תקסב ס"ו) ובמקומה
D=load(6)
for k,e in enumerate(D):
    if e[0]=='note' and e[1].startswith('במנחה של ערב התענית'):
        e[1]='בתפלת המנחה שלפני התענית אומר בשומע תפלה, או אחר שסיים תפלתו קודם שיעקור רגליו. הגה: וטוב יותר לקבלו אחר תפלה מבשעת תפלה, כדי שלא להפסיק תפלתו (שו"ע או"ח סי׳ תקסב ס"ו):'
        if D[k+1][0]=='small': D[k+1][1]='הֲרֵינִי בְּתַעֲנִית יָחִיד מָחָר. יְהִי רָצוֹן שֶׁתְּהֵא תְּפִלָּתִי בְּיוֹם תַּעֲנִיתִי מְקֻבֶּלֶת:'
save(6,D)
# 5. "אלהי נצור" בשבת ויום טוב בסוגריים (בחול כרגיל)
for i in (8,9,10):
    D=load(i); ch=False
    for e in D:
        if e[0]=='t' and S(e[1]).startswith('אלהי נצור') and not e[1].startswith('('):
            k=e[1].find('יִהְיוּ לְרָצוֹן')
            if k>0: e[1]='('+e[1][:k].rstrip()+') '+e[1][k:]
            else: e[1]='('+e[1]+')'
            ch=True
    if ch: save(i,D)
# 6. בהשכמת הבוקר: בלי "מה טובו" ו"אדון עולם" (כאזור אליהו)
D=load(1)
D=[e for e in D if not ((e[0]=='t' and S(e[1]).startswith('מהטבו')) or (e[0]=='poem' and S(e[1][0]).startswith('אדון עולם')))]
save(1,D)
# 7. אחר מנחה של שבת: בלי "ברכי נפשי" ושיר המעלות; ופרקי אבות במקומם (כאזור אליהו)
D8=load(8)
a=next(k for k,e in enumerate(D8) if e[0]=='note' and 'ברכי נפשי' in e[1])
b=next(k for k,e in enumerate(D8) if e[0]=='title' and e[1]=='סעודה שלישית')
D11=load(11)
s=next((k for k,e in enumerate(D11) if e[0]=='title' and e[1]=='פרקי אבות'),None)
avos=[]
if s is not None:
    t=next((k for k in range(s+1,len(D11)) if D11[k][0]=='title'),len(D11))
    avos=D11[s:t]; D11=D11[:s]+D11[t:]; save(11,D11)
    avos[0]=['h','פרקי אבות']
    avos.insert(1,['note','אחר מנחה של שבת, מפסח ועד ראש השנה, אומרים פרק אחד בכל שבת:'])
D8=D8[:a]+avos+D8[b:]
save(8,D8)
