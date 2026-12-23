# round 4: eyeball pass against Ishei Yisrael scans (Shabbos onward)
from cfix import apply
F8=[
('אין לנו מלך עוזר וסומך אלא אתה','אֵין לָנוּ מֶלֶךְ אֶלָּא אָתָּה'),
('והמשיח אלמים','וְהַמֵּשִׂיחַ אִלְּמִים'),
('המהלל ברוב התשבחות המנהג','הַמְהֻלָּל בְּרוֹב הַתִּשְׁבָּחוֹת. הַמְנַהֵג'),
('שוכן עד מרום','שׁוֹכֵן עַד מָרוֹם'),
('המשבח והמפאר והמתנשא מימות עולם','הַמְשֻׁבָּח וְהַמְפֹאָר וְהַמִּתְנַשֵּׂא מִימוֹת עוֹלָם'),
('אין כערכך ואין זולתך','אֵין כְּעֶרְכְּךָ וְאֵין זוּלָתֶךָ'),
('אין כערכך יהוה','אֵין כְּעֶרְכְּךָ יְהֹוָה'),
('חסד ורחמים מלא כבודו','חֶסֶד וְרַחֲמִים לִפְנֵי כְבוֹדוֹ'),
('זה שבח של יום השביעי שבו שבת אל מכל','זֶה שֶׁבַח שֶׁלַּיּוֹם הַשְּׁבִיעִי. שֶׁבּוֹ שָׁבַת אֵל מִכָּל'),
]
apply('sec8.json',F8)
F8+=[]
apply('sec8.json',[
('נתת בעמדו לפניך','נָתַתָּ (לּוֹ). בְּעָמְדוֹ לְפָנֶיךָ'),
])
apply('sec7.json',[
('ההם בזמן הזה','הָהֵם בַּזְּמַן הַזֶּה'),
('ואחר כך באו','וְאַחַר כֵּן בָּאוּ'),
('והשבות לו גמולו בראשו','וַהֲשֵׁבוֹתָ לּוֹ אֶת גְּמוּלוֹ עַל רֹאשׁוֹ'),
])
import json,re
from cfix import N,strip_map
S=json.load(open('sec8.json')); out=[]
for i,(t,x) in enumerate(S):
    if isinstance(x,str) and t=='t':
        s,m=strip_map(N(x))
        # Shabbos Rosh Chodesh: no "kadshenu bemitzvosecha" (IY p277, AE)
        if s.lstrip(' .').startswith('קדשנו במצותך') and 'כי בעמך ישראל בחרת' in s:
            xx=N(x); j=s.index('כי בעמך'); x=xx[m[j]:]
        if s.startswith('עלת שבת בשבתו') and i>0 and 'ובראשי חדשיכם' in strip_map(N(S[i+1][1]))[0]:
            out.append([t,x]); out.append(['small','(זֶה קָרְבַּן שַׁבָּת וְקָרְבַּן הַיּוֹם כָּאָמוּר:)']); continue
    out.append([t,x])
json.dump(out,open('sec8.json','w'),ensure_ascii=False)

# --- after Ein Kelokeinu on Shabbos: Pitum haKetores, haShir, Tana dvei Eliyahu, Amar R' Elazar, Kaddish deRabanan (IY p281-282, AE p273)
PIT='פִּטּוּם הַקְּטֹרֶת. הַצֳּרִי וְהַצִּפֹּרֶן הַחֶלְבְּנָה וְהַלְּבוֹנָה מִשְׁקַל שִׁבְעִים שִׁבְעִים מָנֶה. מוֹר וּקְצִיעָה שִׁבֹּלֶת נֵרְדְּ וְכַרְכֹּם מִשְׁקַל שִׁשָּׁה עָשָׂר שִׁשָּׁה עָשָׂר מָנֶה. הַקּשְׁטְ שְׁנֵים עָשָׂר. וְקִלּוּפָה שְׁלשָׁה. וְקִנָּמוֹן תִּשְׁעָה. בֹּרִית כַּרְשִׁינָה תִּשְׁעָה קַבִּין. יֵין קַפְרִיסִין סְאִין תְּלָתָא וְקַבִּין תְּלָתָא. וְאִם אֵין לוֹ יֵין קַפְרִיסִין מֵבִיא חֲמַר חִוַּרְיָן עַתִּיק: מֶלַח סְדוֹמִית רֹבַע (הַקָּב). מַעֲלֶה עָשָׁן כָּל שֶׁהוּא: רַבִּי נָתָן אוֹמֵר אַף כִּפַּת הַיַּרְדֵּן כָּל שֶׁהוּא. וְאִם נָתַן בָּהּ דְּבַשׁ פְּסָלָהּ. וְאִם חִסַּר אַחַת מִכָּל סַמָּנֶיהָ חַיָּב מִיתָה:'
RSH='רַבָּן שִׁמְעוֹן (בֶּן גַּמְלִיאֵל) אוֹמֵר. הַצֳּרִי אֵינוֹ אֶלָּא שְׂרָף הַנּוֹטֵף מֵעֲצֵי הַקְּטָף. בֹּרִית כַּרְשִׁינָה שֶׁשָּׁפִין בָּהּ אֶת הַצִּפֹּרֶן כְּדֵי שֶׁתְּהֵא נָאָה: יֵין קַפְרִיסִין שֶׁשּׁוֹרִין בּוֹ אֶת הַצִּפֹּרֶן כְּדֵי שֶׁתְּהֵא עַזָּה: וַהֲלֹא מֵי רַגְלַיִם יָפִין לָהּ אֶלָּא שֶׁאֵין מַכְנִיסִין מֵי רַגְלַיִם בָּעֲזָרָה מִפְּנֵי הַכָּבוֹד:'
SHIR='הַשִּׁיר שֶׁהַלְוִיִּם הָיוּ אוֹמְרִים בְּבֵית הַמִּקְדָּשׁ: בַּיּוֹם הָרִאשׁוֹן הָיוּ אוֹמְרִים. לַיהֹוָה הָאָרֶץ וּמְלוֹאָהּ תֵּבֵל וְיֹשְׁבֵי בָהּ: בַּשֵּׁנִי הָיוּ אוֹמְרִים. גָּדוֹל יְהֹוָה וּמְהֻלָּל מְאֹד בְּעִיר אֱלֹהֵינוּ הַר קָדְשׁוֹ: בַּשְּׁלִישִׁי הָיוּ אוֹמְרִים. אֱלֹהִים נִצָּב בַּעֲדַת אֵל בְּקֶרֶב אֱלֹהִים יִשְׁפֹּט: בָּרְבִיעִי הָיוּ אוֹמְרִים. אֵל נְקָמוֹת יְהֹוָה אֵל נְקָמוֹת הוֹפִיעַ: בַּחֲמִישִׁי הָיוּ אוֹמְרִים. הַרְנִינוּ לֵאלֹהִים עוּזֵּנוּ הָרִיעוּ לֵאלֹהֵי יַעֲקֹב: בַּשִּׁשִּׁי הָיוּ אוֹמְרִים. יְהֹוָה מָלָךְ גֵּאוּת לָבֵשׁ לָבֵשׁ יְהֹוָה עֹז הִתְאַזָּר אַף תִּכּוֹן תֵּבֵל בַּל תִּמּוֹט: בַּשַּׁבָּת הָיוּ אוֹמְרִים. מִזְמוֹר שִׁיר לְיוֹם הַשַּׁבָּת. מִזְמוֹר שִׁיר לֶעָתִיד לָבֹא. לְיוֹם שֶׁכֻּלּוֹ שַׁבָּת וּמְנוּחָה לְחַיֵּי הָעוֹלָמִים:'
TANA='תנא דבי אליהו כל השונה הלכות בכל יום מובטח לו שהוא בן עולם הבא שנאמר הליכות עולם לו אל תקרי הליכות אלא הלכות:'
S=json.load(open('sec8.json'))
ins=[i for i,(t,x) in enumerate(S) if t=='t' and isinstance(x,str) and 'שהקטירו אבותינו לפניך' in strip_map(N(x))[0] and 'אין כאלהינו' in strip_map(N(x))[0]]
amar=[x for t,x in S if t=='t' and isinstance(x,str) and strip_map(N(x))[0].startswith('אמר רבי אלעזר אמר רבי חנינא')][0]
kd=[i for i,(t,x) in enumerate(S) if t=='h' and x=='קדיש דרבנן'][0]
e=kd+1
while S[e][0] not in('h','title'): e+=1
KD=[list(z) for z in S[kd:e]]
if ins and not any(isinstance(x,str) and x.startswith('פִּטּוּם הַקְּטֹרֶת.') for t,x in S):
    i=ins[0]
    S[i+1:i+1]=[['t',PIT],['t',RSH],['t',SHIR],['small',TANA],['t',amar]]+KD
    json.dump(S,open('sec8.json','w'),ensure_ascii=False)

# --- Shabbos mincha: the closing "Elokeinu... retzei bimnuchaseinu ... veyanuchu vam" was missing (IY p291)
S=json.load(open('sec8.json'))
if not any(isinstance(x,str) and 'וינוחו בם' in strip_map(N(x))[0] for t,x in S):
    src=[x for t,x in S if t=='t' and isinstance(x,str) and strip_map(N(x))[0].startswith('אלהינו ואלהי אבותינו רצה במנוחתנו') and 'וינוחו בו' in strip_map(N(x))[0] and 'מקדש השבת' in strip_map(N(x))[0]][0]
    new=N(src).replace(N('וְיָנוּחוּ בוֹ'),N('וְיָנוּחוּ בָם'))
    assert new!=N(src)
    k=[i for i,(t,x) in enumerate(S) if t=='t' and isinstance(x,str) and strip_map(N(x))[0].startswith('יכירו בניך וידעו')][0]
    S.insert(k+1,['t',new]); json.dump(S,open('sec8.json','w'),ensure_ascii=False)
apply('sec8.json',[('תהום רבהאדם ובהמה','תְּהוֹם רַבָּה אָדָם וּבְהֵמָה')])
S=json.load(open('sec8.json'))
for i,(t,x) in enumerate(S):
    if t=='t' and isinstance(x,str):
        s,m=strip_map(N(x))
        if s.startswith('בואי בשלום עטרת בעלה') or s.startswith('באי בשלום עטרת בעלה'):
            S[i]=[t,'בּוֹאִי בְשָׁלוֹם עֲטֶרֶת בַּעְלָהּ. גַּם בְּשִׂמְחָה וּבְצָהֳלָה. תּוֹךְ אֱמוּנֵי עַם סְגֻלָּה. בּוֹאִי כַלָּה בּוֹאִי כַלָּה:']
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
# Bameh Madlikin per IY p213-214
apply('sec8.json',[
('שעל פני המים ולא בזפת','שֶׁעַל פְּנֵי הַמָּיִם: לֹא בְזֶפֶת'),
('רבי אליעזר אומר טמאה ואין מדליקין בה','רַבִּי אֱלִיעֶזֶר אוֹמֵר טְמֵאָה הִיא וְאֵין מַדְלִיקִין בָּהּ'),
('רבי עקיבא אומר טהורה ומדליקין בה','רַבִּי עֲקִיבָא אוֹמֵר טְהוֹרָה הִיא וּמַדְלִיקִין בָּהּ'),
('שתהא מנטפת אפלו היא','שֶׁתְּהֵא מְנַטֶּפֶת וַאֲפִילוּ הִיא'),
('לא ימלא אדם את הקערה שמן','לֹא יְמַלֵּא אָדָם קְעָרָה שֶׁמֶן'),
('רוח רעה ואם בשביל החולה','רוּחַ רָעָה אוֹ בִּשְׁבִיל הַחוֹלֶה'),
('חיב ורבי יוסי פוטר','חַיָּב. רַבִּי יוֹסֵי פּוֹטֵר'),
('בנדה ובחלה ובהדלקת','בַּנִּדָּה בַּחַלָּה וּבְהַדְלָקַת'),
('ספק חשכה ספק אין חשכה','סָפֵק חֲשֵׁכָה סָפֵק אֵינָהּ חֲשֵׁכָה'),
('למשמש בבגדו ערב שבת','לְמַשְׁמֵשׁ בִּבְגָדָיו בְּעֶרֶב שַׁבָּת'),
('הלכתא רבתי לשבתא','הִלְכְתָא רַבְּתָא לְשַׁבְּתָא'),
])
# Hashkiveinu on Shabbos: "ushmor tzeseinu" was missing (IY p220, AE p201)
for fn in ('sec8.json','sec9.json','sec10.json'):
    S=json.load(open(fn)); ch=False
    for i,(t,x) in enumerate(S):
        if t=='t' and isinstance(x,str):
            xx=N(x); s,m=strip_map(xx)
            if s.startswith('השכיבנו') and 'ושמור צאתנו' not in s and 'ופרוש עלינו סכת שלומך. ברוך' in s:
                j=s.index('ופרוש עלינו סכת שלומך. ברוך')
                S[i]=[t,xx[:m[j]]+N('וּשְׁמוֹר צֵאתֵנוּ וּבוֹאֵנוּ לְחַיִּים וּלְשָׁלוֹם מֵעַתָּה וְעַד עוֹלָם. ')+xx[m[j]:]]; ch=True
    if ch: json.dump(S,open(fn,'w'),ensure_ascii=False)
# Shalom Aleichem: IY p229 prints "tzeischem" in parentheses, and notes the Gra's view on Ribon kol haolamim
S=json.load(open('sec8.json'))
for i,(t,x) in enumerate(S):
    if t=='t' and isinstance(x,str):
        s,m=strip_map(N(x))
        if s.startswith('צאתכם לשלום מלאכי השלום'): S[i]=[t,'('+x.strip()+')']
    if t=='note' and isinstance(x,str) and x.startswith('תפילה זו יאמר בכל ליל שבת') and 'הגר"א' not in x:
        S[i]=[t,x+' (באישי ישראל העיר: לדעת הגר"א אין לומר שום בקשות ותחנונים בשבת קודש.)']
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
apply('sec8.json',[
('כל בני אדם וחוה ובעיני','כָּל בְּנֵי אָדָם וּבְעֵינֵי'),
('וזכני לקבל שבתות','וְזַכֵּנוּ לְקַבֵּל שַׁבָּתוֹת'),
('והסר ממני ומכל עמך בית ישראל','וְהָסֵר מִמֶּנִּי וּמִכָּל בְּנֵי בֵיתִי וּמִכָּל עַמְּךָ בֵּית יִשְׂרָאֵל'),
('לגאלני ולעורר לבי','לְגָאֳלֵנִי לְעוֹרֵר לִבִּי'),
('ואז אשמר לפקודיך וחקיך','וְאָז אֶשְׁמוֹר פִּקּוּדֶיךָ וְחֻקֶּיךָ'),
])

# --- remove inserts that cannot occur: Ya'aleh veYavo in Retzei of any musaf; Al haNisim on Yom Tov; Purim on Rosh Chodesh
def prune(fn):
    S=json.load(open(fn)); last=''; kill=set()
    for i,(t,x) in enumerate(S):
        if not isinstance(x,str): continue
        if t=='title' or (t=='h' and any(k in x for k in('מוסף','תפלת','שמונה','שחרית','מנחה','ערבית'))): last=x
        if t!='note': continue
        musaf='מוסף' in last; yt='יום טוב' in last or 'שלש רגלים' in last; rc='ראש חודש' in last and musaf and 'שבת' not in last
        if x.startswith('בראש חדש ובחול המועד') and (musaf or yt): kill|={i,i+1}
        if x.startswith('בחנוכה ובפורים אומרים'):
            if yt: kill|=set(range(i,i+6))
            elif rc: S[i]=[t,'בחנוכה אומרים:']; kill|={i+2,i+4,i+5}
    if kill:
        S=[z for i,z in enumerate(S) if i not in kill]; json.dump(S,open(fn,'w'),ensure_ascii=False)
    return len(kill)
for fn in ('sec8.json','sec9.json'): print('pruned',fn,prune(fn))
# no "aseres yemei teshuva" inserts in Rosh Chodesh musaf / Yom Tov tefillos
S=json.load(open('sec9.json')); kill=set(); last=''
for i,(t,x) in enumerate(S):
    if not isinstance(x,str): continue
    if t=='title': last=x
    if t=='h' and any(k in x for k in('מוסף','תפלת')): last=x
    if t=='note' and x.startswith('בעשרת ימי תשובה') and any(k in last for k in('ראש חודש','יום טוב','שלש רגלים')):
        kill.add(i)
        if len(x.strip())<=20: kill.add(i+1)
if kill:
    S=[z for i,z in enumerate(S) if i not in kill]; json.dump(S,open('sec9.json','w'),ensure_ascii=False); print('asy pruned',len(kill))
# Yom Tov musaf kedusha: "Adir adireinu" (AE p358)
S=json.load(open('sec9.json'))
if not any(isinstance(x,str) and 'אדיר אדירנו' in strip_map(N(x))[0] for t,x in S):
    for i,(t,x) in enumerate(S):
        if t=='t' and isinstance(x,str) and strip_map(N(x))[0].strip().startswith('אני יהוה אלהיכם') and len(x)<60:
            S[i+1:i+1]=[['note','קהל וחזן (בשבת חול המועד אין אומרים, והחזן ממשיך "ובדברי קדשך"):'],['t','אַדִּיר אַדִּירֵנוּ יְהֹוָה אֲדֹנֵינוּ מָה אַדִּיר שִׁמְךָ בְּכָל הָאָרֶץ: וְהָיָה יְהֹוָה לְמֶלֶךְ עַל כָּל הָאָרֶץ בַּיּוֹם הַהוּא יִהְיֶה יְהֹוָה אֶחָד וּשְׁמוֹ אֶחָד:']]
            break
    json.dump(S,open('sec9.json','w'),ensure_ascii=False)
# YT musaf per IY p373-374
S=json.load(open('sec9.json')); out=[]; skip=False
for i,(t,x) in enumerate(S):
    if skip: skip=False; continue
    if t=='t' and isinstance(x,str):
        s=strip_map(N(x))[0]
        if s.startswith('ואת מוסף (לשבת') and S[i+1][0]=='note' and S[i+1][1].strip().startswith('יום'):
            out.append([t,'וְאֶת מוּסַף יוֹם (לשבת: וְאֶת מוּסְפֵי יוֹם הַשַּׁבָּת הַזֶּה וְיוֹם)']); skip=True; continue
        if s.startswith('עלת שבת בשבתו') and 'קרבן שבת' not in s and 'ליום' in S[i+1][1]:
            out.append([t,x.rstrip(': ')+' (זֶה קָרְבַּן שַׁבָּת וְקָרְבַּן הַיּוֹם כָּאָמוּר):']); continue
    out.append([t,x])
json.dump(out,open('sec9.json','w'),ensure_ascii=False)

# ---------- Rosh Hashana (IY p392-403)
apply('sec10.json',[('ותלמדנו לעשות חקי רצונך','וַתְּלַמְּדֵנוּ לַעֲשׂוֹת בָּהֶם חֻקֵּי רְצוֹנֶךָ')])
S=json.load(open('sec10.json')); out=[]; n=len(S); i=0
while i<n:
    t,x=S[i]
    if t=='t' and isinstance(x,str):
        xx=N(x); s,m=strip_map(xx)
        # chasima of shalom: IY brackets "oseh hashalom"
        k=s.find('ברוך אתה יהוה עשה השלום: המברך')
        if k<0: k=s.find('ברוך אתה יהוה עושה השלום: המברך')
        if k>=0:
            j=s.index('המברך',k); x=xx[:m[k]]+N('בָּרוּךְ אַתָּה יְהֹוָה [עוֹשֶׂה הַשָּׁלוֹם] ')+xx[m[j]:]; xx=N(x); s,m=strip_map(xx)
        # morid hatal
        k=s.find('אתה רב להושיע: מכלכל')
        if k>=0 and 'מוריד הטל' not in s:
            j=s.index('מכלכל',k); x=xx[:m[j]]+N('מוֹרִיד הַטָּל: ')+xx[m[j]:]; xx=N(x); s,m=strip_map(xx)
        # kiddush RH
        if s.strip()=='סברי מרנן ורבותי:': x='סַבְרִי מָרָנָן וְרַבָּנָן וְרַבּוֹתַי:'
        if s.strip().startswith('ברשות מרנן ורבותי') and i+1<n and 'המוציא לחם' in strip_map(N(S[i+1][1]))[0]:
            i+=2; continue
        if s.startswith('ויהי ערב ויהי בקר: יום הששי') and (not out or out[-1][0]!='note'):
            out.append(['note','כשחל ראש השנה בשבת מתחילין "יום הששי", ובחול מתחילין "סברי מרנן":'])
        if 'שהחינו וקימנו' in s and i+1<n and 'בורא מאורי האש' in strip_map(N(S[i+1][1]))[0]:
            # shehecheyanu comes after havdala (yaknehaz); drop this copy, add rubric for motzaei Shabbos
            out.append(['note','כשחל במוצאי שבת מוסיפים (יקנה"ז):']); i+=1; continue
        if 'שהחינו וקימנו' in s and out and 'המבדיל בין קדש לקדש' in strip_map(N(out[-1][1]))[0]:
            out.append(['note','ומברכים שהחיינו:'])
    out.append([t,x]); i+=1
json.dump(out,open('sec10.json','w'),ensure_ascii=False)
S=json.load(open('sec10.json'))
if not any(isinstance(x,str) and 'שנה טובה ומתוקה' in strip_map(N(x))[0] for t,x in S):
    k=[i for i,(t,x) in enumerate(S) if t=='note' and x.startswith('בליל שני מברך "שהחיינו"')][0]
    S[k+1:k+1]=[['note','נוהגים לאכול בליל ראש השנה תפוח מתוק בדבש. מברך על התפוח "בורא פרי העץ", ואחר שאכל ממנו אומר:'],['t','יְהִי רָצוֹן מִלְּפָנֶיךָ יְהֹוָה אֱלֹהֵינוּ וֵאלֹהֵי אֲבוֹתֵינוּ שֶׁתְּחַדֵּשׁ עָלֵינוּ שָׁנָה טוֹבָה וּמְתוּקָה:']]
    json.dump(S,open('sec10.json','w'),ensure_ascii=False)
apply('sec10.json',[
('יצחק בנו על גבי המזבח','יִצְחָק בְּנוֹ עַל גַּב הַמִּזְבֵּחַ'),
('ועקדת יצחק לזרעו (של יעקב) היום','וַעֲקֵדַת יִצְחָק לְזַרְעוֹ הַיּוֹם'),
])

# ---------- Yom Kippur (IY p445-449)
apply('sec10.json',[
('שתכפר לנו על כל חטאתינו. ותסלח לנו על כל עונותינו. ותמחל לנו על כל פשעינו','שֶׁתִּסְלַח לָנוּ עַל כָּל חַטֹּאתֵינוּ. וְתִמְחָל לָנוּ עַל כָּל עֲוֹנוֹתֵינוּ. וּתְכַפֶּר לָנוּ עַל כָּל פְּשָׁעֵינוּ'),
('אלהינו ואלהי אבותינו תבא לפניך תפלתנו','אֱלֹהֵינוּ וֵאלֹהֵי אֲבוֹתֵינוּ [אָנָּא] תָּבֹא לְפָנֶיךָ תְּפִלָּתֵנוּ'),
('מוחל וסולח אלא אתה: ברוך אתה יהוה מלך מוחל','מוֹחֵל וְסוֹלֵחַ (אֶלָּא אָתָּה): בָּרוּךְ אַתָּה יְהֹוָה מֶלֶךְ מוֹחֵל'),
])

# ---------- Kaparos (IY p437)
S=json.load(open('sec10.json'))
if not any(isinstance(x,str) and 'זה חליפתי' in strip_map(N(x))[0] for t,x in S):
    from pas import verses
    P=lambda ref: ' '.join(N(x).replace('ׇ','ָ').replace('׃',':') for x in verses(ref))
    vs=' '.join(P(r) for r in ['Psalms 107:10','Psalms 107:14','Psalms 107:17','Psalms 107:18','Psalms 107:19','Psalms 107:20','Psalms 107:21','Job 33:23','Job 33:24'])
    K=[['h','סדר כפרות'],
       ['note','לוקח הכפרה בידו הימנית ואומר "נפש תחת נפש", ואומר בזה הלשון ג׳ פעמים:'],
       ['t','בְּנֵי אָדָם '+vs],
       ['note','מי שמסבב לעצמו יאמר בלשון הזה ג׳ פעמים:'],
       ['t','זֶה חֲלִיפָתִי. זֶה תְּמוּרָתִי. זֶה כַּפָּרָתִי. זֶה הַתַּרְנְגוֹל יֵלֵךְ לְמִיתָה. וַאֲנִי אֶכָּנֵס וְאֵלֵךְ לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:'],
       ['note','מי שמסבב לעצמו ולאחר עמו:'],
       ['t','זֶה חֲלִיפָתֵנוּ. זֶה תְּמוּרָתֵנוּ. זֶה כַּפָּרָתֵנוּ. זֶה הַתַּרְנְגוֹל יֵלֵךְ לְמִיתָה. וַאֲנַחְנוּ נִכָּנֵס וְנֵלֵךְ לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:'],
       ['note','מי שמסבב לזכר אחר:'],
       ['t','זֶה חֲלִיפָתְךָ. זֶה תְּמוּרָתְךָ. זֶה כַּפָּרָתְךָ. זֶה הַתַּרְנְגוֹל יֵלֵךְ לְמִיתָה. וְאַתָּה תִּכָּנֵס וְתֵלֵךְ לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:'],
       ['note','לשנים או לשלשה זכרים:'],
       ['t','זֶה חֲלִיפַתְכֶם. זֶה תְּמוּרַתְכֶם. זֶה כַּפָּרַתְכֶם. זֶה הַתַּרְנְגוֹל יֵלֵךְ לְמִיתָה. וְאַתֶּם תִּכָּנְסוּ וְתֵלְכוּ לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:'],
       ['note','לנקבה אחת:'],
       ['t','זֹאת חֲלִיפָתֵךְ. זֹאת תְּמוּרָתֵךְ. זֹאת כַּפָּרָתֵךְ. זֹאת הַתַּרְנְגֹלֶת תֵּלֵךְ לְמִיתָה. וְאַתְּ תִּכָּנְסִי וְתֵלְכִי לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:'],
    ]
    k=[i for i,(t,x) in enumerate(S) if t=='title' and x.startswith('יום הכפורים')][0]
    S[k+1:k+1]=K; json.dump(S,open('sec10.json','w'),ensure_ascii=False)
# Neila (IY p471-472)
S=json.load(open('sec10.json'))
for i,(t,x) in enumerate(S):
    if t=='t' and isinstance(x,str):
        xx=N(x); s,m=strip_map(xx)
        if s.startswith('אתה הבדלת אנוש מראש'):
            k=s.find('באהבה את יום הכפרים הזה, קץ')
            if k>=0:
                j=s.index('הכפרים',k); xx=xx[:m[j]]+N('(צוֹם) ')+xx[m[j]:]; s,m=strip_map(xx)
            k=s.find('מוחל וסולח אלא אתה')
            if k>=0:
                j=s.index('אלא אתה',k); e=j+len('אלא אתה'); end=m[e] if e<len(m) else len(xx)
                xx=xx[:m[j]]+'('+xx[m[j]:end].rstrip(': ')+')'+':'
            S[i]=[t,xx]
json.dump(S,open('sec10.json','w'),ensure_ascii=False)
apply('sec10.json',[('למען נחדל מעשק ידנו, ונשוב','לְמַעַן נֶחְדַּל מֵעֹשֶׁק יָדֵינוּ וְנָשׁוּב')])
# Seuda shlishis: Atkinu per IY p298
S=json.load(open('sec8.json')); out=[]; i=0
while i<len(S):
    t,x=S[i]
    if t=='t' and isinstance(x,str) and strip_map(N(x))[0].startswith('אתקינו סעודתא דמהימנותא שלמתא') and 'נ"א' in x:
        out.append([t,'אַתְקִינוּ סְעוּדָתָא דִמְהֵימְנוּתָא. שְׁלֵימָתָא חֶדְוָתָא דְמַלְכָּא קַדִּישָׁא: אַתְקִינוּ סְעוּדָתָא דְמַלְכָּא. דָּא הִיא סְעוּדָתָא דִּזְעֵיר אַנְפִּין וְעַתִּיקָא קַדִּישָׁא. וַחֲקַל תַּפּוּחִין אַתְיָן לְסַעֲדָא בַּהֲדֵהּ:'])
        if strip_map(N(S[i+1][1]))[0].startswith('דא היא סעודתא'): i+=1
        i+=1; continue
    out.append([t,x]); i+=1
json.dump(out,open('sec8.json','w'),ensure_ascii=False)
apply('sec9.json',[('המנבח. אז אגמור','הַמְנַבֵּחַ. וְאָז אֶגְמוֹר'),('מצר המנבח אז אגמור','מִצָּר הַמְנַבֵּחַ. וְאָז אֶגְמוֹר')])
S=json.load(open('sec9.json'))
for z in S:
    if z[0] in('t','poem') and isinstance(z[1],str) and strip_map(N(z[1]))[0].startswith('אז אגמור בשיר מזמור'):
        z[1]=N('וְ')+N(z[1])
json.dump(S,open('sec9.json','w'),ensure_ascii=False)

# ---------- Pirkei Avos per IY p302-328 (eyeball pass)
apply('sec11.json',[
('כל זמן שאדם מרבה שיחה עם האשה','כָּל הַמַּרְבֶּה שִׂיחָה עִם הָאִשָּׁה'),
('וכשיהיו בעלי דינין עומדים','וּכְשֶׁיִּהְיוּ בַּעֲלֵי הַדִּין עוֹמְדִים'),
('נגד שמא אבד שמה','נְגִיד שְׁמָא, אֲבַד שְׁמֵהּ'),
('ולא המדרש הוא העקר אלא המעשה','וְלֹא הַמִּדְרָשׁ עִקָּר אֶלָּא הַמַּעֲשֶׂה'),
('כנגד הפסדה והסתכל בשלשה','כְּנֶגֶד הֶפְסֵדָהּ. הִסְתַּכֵּל בִּשְׁלֹשָׁה'),
('וכל מעשיך בספר נכתבין','וְכָל מַעֲשֶׂיךָ בַּסֵּפֶר נִכְתָּבִים'),
('אלעזר בן ערך מעין המתגבר','אֶלְעָזָר בֶּן עֲרָךְ, כְּמַעְיָן הַמִּתְגַּבֵּר'),
('בכף מאזנים ורבי אליעזר בן הורקנוס אף עמהם ורבי אלעזר בן ערך בכף שניה','בְּכַף מֹאזְנַיִם וֶאֱלִיעֶזֶר בֶּן הוֹרְקְנוֹס אַף עִמָּהֶם, וְאֶלְעָזָר בֶּן עֲרָךְ בְּכַף שְׁנִיָּה'),
('ולא אתה בן חורין לבטל ממנה','וְלֹא אַתָּה בֶן חוֹרִין לְהִבָּטֵל מִמֶּנָּה'),
('נותנים לך שכר הרבה','נוֹתְנִין לְךָ שָׂכָר הַרְבֵּה'),
('ודע מתן שכרן של צדיקים','וְדַע שֶׁמַּתַּן שְׂכָרָן שֶׁל צַדִּיקִים'),
('וכן בדוד הוא אומר (דברי הימים א כט) כי ממך','וְכֵן בְּדָוִד הוּא אוֹמֵר, כִּי מִמְּךָ'),
('מה נאה אילן זה ומה נאה ניר זה','מַה נָּאֶה אִילָן זֶה, מַה נָּאֶה נִיר זֶה'),
('והגבאים מחזירים תדיר','וְהַגַּבָּאִים מַחֲזִירִין תָּדִיר'),
('רבי אליעזר (בן) חסמא','רַבִּי אֶלְעָזָר (בֶּן) חִסְמָא'),
('הוא בעל דין והוא עתיד לדון','הוּא בַּעַל דִּין, הוּא עָתִיד לָדוּן'),
('ולא מקח שחד שהכל שלו ודע','וְלֹא מִקַּח שֹׁחַד. וְדַע'),
('עד שבא אברהם וקבל עליו שכר כלם','עַד שֶׁבָּא אַבְרָהָם אָבִינוּ וְקִבֵּל שְׂכַר כֻּלָּם'),
('פי הארץ ופי הבאר ופי האתון והקשת והמן והמטה והשמיר והכתב והמכתב','פִּי הָאָרֶץ, פִּי הַבְּאֵר, פִּי הָאָתוֹן, הַקֶּשֶׁת, וְהַמָּן, וְהַמַּטֶּה, וְהַשָּׁמִיר, הַכְּתָב, וְהַמִּכְתָּב'),
('רעב של בצרת באה מקצתן','רָעָב שֶׁל בַּצֹּרֶת בָּא, מִקְצָתָן'),
('ושל בצרת באה ושלא','וְשֶׁל בַּצֹּרֶת בָּא. וְשֶׁלֹּא'),
('רעב של כליה באה','רָעָב שֶׁל כְּלָיָה בָּא'),
('גלות באה לעולם על עובדי עבודת כוכבים','גָּלוּת בָּאָה לָעוֹלָם עַל עֲבוֹדַת כּוֹכָבִים'),
('ועל השמטת הארץ','וְעַל שְׁמִטַּת הָאָרֶץ'),
('שבששית ובמוצאי שביעית מפני','שֶׁבַּשִּׁשִּׁית. בְּמוֹצָאֵי שְׁבִיעִית, מִפְּנֵי'),
('פרות שביעית ובמוצאי החג','פֵּרוֹת שְׁבִיעִית. בְּמוֹצָאֵי הֶחָג'),
('חסיד שלי שלי ושלך שלי רשע','חָסִיד. שֶׁלְּךָ שֶׁלִּי וְשֶׁלִּי שֶׁלִּי, רָשָׁע'),
('מהר לשמע ומהר לאבד','מָהִיר לִשְׁמוֹעַ וּמָהִיר לְאַבֵּד'),
('מהר לשמע וקשה לאבד','מָהִיר לִשְׁמוֹעַ וְקָשֶׁה לְאַבֵּד'),
('קשה לשמע ומהר לאבד','קָשֶׁה לִשְׁמוֹעַ וּמָהִיר לְאַבֵּד'),
('הכל משפך שמכניס','הַכֹּל. וּמַשְׁפֵּךְ, שֶׁמַּכְנִיס'),
('איזו היא אהבה התלויה בדבר','אֵיזוֹ הִיא אַהֲבָה שֶׁהִיא תְלוּיָה בְדָבָר'),
('ונפש שפלה מתלמידיו של אברהם','וְנֶפֶשׁ שְׁפָלָה, תַּלְמִידָיו שֶׁל אַבְרָהָם'),
('ונפש רחבה מתלמידיו של בלעם','וְנֶפֶשׁ רְחָבָה, תַּלְמִידָיו שֶׁל בִּלְעָם'),
('וקל כנשר ורץ כצבי','וְקַל כַּנֶּשֶׁר, רָץ כַּצְּבִי'),
('בן עשר למשנה','בֶּן עֶשֶׂר שָׁנִים לַמִּשְׁנָה'),
('להיות צדיק וחסיד וישר ונאמן','לִהְיוֹת צַדִּיק חָסִיד יָשָׁר וְנֶאֱמָן'),
('שאינו פוסק והוי צנוע','שֶׁאֵינוֹ פוֹסֵק, וְהֹוֶה צָנוּעַ'),
('והכהנה בעשרים וארבע והתורה','וְהַכְּהֻנָּה נִקְנֵית בְּעֶשְׂרִים וְאַרְבָּעָה, וְהַתּוֹרָה'),
('את התוכחות מתרחק מן הכבוד','אֶת הַתּוֹכָחוֹת, וּמִתְרַחֵק מִן הַכָּבוֹד'),
('עם חברו מכריעו לכף זכות מעמידו על האמת','עִם חֲבֵרוֹ, וּמַכְרִיעוֹ לְכַף זְכוּת, וּמַעֲמִידוֹ עַל הָאֱמֶת'),
('על השלום מתישב לבו','עַל הַשָּׁלוֹם, וּמִתְיַשֵּׁב לִבּוֹ'),
('אמרתי לו בני אם אתה נותן','אָמַרְתִּי לוֹ, אִם אַתָּה נוֹתֵן'),
('ולי הזהב אמר יהוה צבאות','וְלִי הַזָּהָב נְאֻם יְהֹוָה צְבָאוֹת'),
])
S=json.load(open('sec11.json'))
def cs(x): return strip_map(N(x))[0]
for i,(t,x) in enumerate(S):
    if t!='t' or not isinstance(x,str): continue
    xx=N(x); s,m=strip_map(xx)
    # 6:8 verse order per IY, without "ateres chachamim oshram"
    if s.startswith('רבי שמעון בן יהודה משום') and 'עטרת חכמים עשרם' in s:
        a=s.index('ואומר תפארת בחורים'); b=s.index('ואומר עטרת חכמים עשרם'); c=s.index('ואומר עטרת זקנים'); d=s.index('ואומר וחפרה')
        A=xx[:m[a]]; B=xx[m[a]:m[b]]; Z=xx[m[c]:m[d]]; R=xx[m[d]:]
        S[i]=[t,A+Z+B+R]
    # 6:9 Yosi ben Kisma: "vechen kasuv" before "velo od"
    if s.startswith('אמר רבי יוסי בן קסמא') and s.index('ולא עוד')<s.index('וכן כתוב בספר תהלים'):
        a=s.index('ולא עוד'); c=s.index('וכן כתוב בספר תהלים'); d=s.index('ואומר לי הכסף')
        S[i]=[t,xx[:m[a]]+xx[m[c]:m[d]]+xx[m[a]:m[c]]+xx[m[d]:]]
# chamisha kinyanim before Yosi ben Kisma (IY order)
k=[i for i,(t,x) in enumerate(S) if t=='t' and isinstance(x,str) and cs(x).startswith('אמר רבי יוסי בן קסמא')]
h=[i for i,(t,x) in enumerate(S) if t=='t' and isinstance(x,str) and cs(x).startswith('חמשה קנינים')]
if k and h and h[0]==k[0]+1: S[k[0]],S[h[0]]=S[h[0]],S[k[0]]
for z in S:
    if z[0]=='note' and z[1].strip().startswith('ואומרים קדיש דרבנן'): z[1]='עלינו, קדיש יתום.'
json.dump(S,open('sec11.json','w'),ensure_ascii=False)

# ---------- the Name written out uniformly; hoshanos typo
for fn in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(fn)); ch=False
    for z in S:
        if isinstance(z[1],str) and z[0] in('t','small','pasuk','big','poem'):
            y=re.sub('י\u05b0י\u05b8(?![\u05d0-\u05ea\u05b0-\u05c7])',N('יְהֹוָה'),N(z[1]))
            if y!=N(z[1]): z[1]=y; ch=True
    if ch: json.dump(S,open(fn,'w'),ensure_ascii=False)
apply('sec9.json',[('למען ועודך','לְמַעַן וִעוּדָךְ')])
apply('sec9.json',[('גרן ארנן','גֹּרֶן אָרְנָן')])
S=json.load(open('sec9.json'))
for z in S:
    if isinstance(z[1],str) and z[0] in('t','poem'):
        y=N(z[1]).replace('הושע נא',N('הוֹשַׁע נָא')).replace(N('בִּלְתְּךָ אַיִן לְהוֹשִׁיעַ'),N('בִּלְתְּךָ אֵין לְהוֹשִׁיעַ'))
        z[1]=y
json.dump(S,open('sec9.json','w'),ensure_ascii=False)
for fn in ('sec8.json','sec9.json'):
    S=json.load(open(fn))
    for z in S:
        if isinstance(z[1],str) and z[0] in('t','small'):
            z[1]=N(z[1]).replace(N('תּוֹרָתֵינוּ'),N('תּוֹרָתֵנוּ'))
    json.dump(S,open(fn,'w'),ensure_ascii=False)

# ---------- Hoshana Rabba: the second half was missing entirely (IY p581-587, AE p431-436)
import sys
sys.path.insert(0,'/home/claude/sef')
S=json.load(open('sec9.json'))
if not any(isinstance(x,str) and 'אזון חין' in strip_map(N(x))[0] for t,x in S):
    from get import get
    V=list(get("Siddur Sefard, Sukkot, Hoshana Rabba").values())[0]
    cl=lambda s: N(re.sub('<[^>]+>','',s)).replace('\u05c3',':').strip()
    add=[]
    for i in range(25,46):
        s=cl(V[i])
        if not s: continue
        if i in (24,35): add.append(['note',re.sub('[\u0591-\u05c7]','',s)]); continue
        m=re.match(r'^\(([^)]*)\)\s*(.*)$',s)
        if m:
            add.append(['note',re.sub('[\u0591-\u05c7]','',m.group(1))]); s=m.group(2)
        add.append(['t',s])
    k=[i for i,(t,x) in enumerate(S) if t=='title' and x.startswith('חנוכה')][0]
    S[k:k]=add; json.dump(S,open('sec9.json','w'),ensure_ascii=False); print('hoshana rabba added',len(add))
apply('sec9.json',[
('אשר מעשק עדה חדל','מֵעִקְּשׁוּת לֵב עֵדָה חִדֵּל'),
('לפוצחי מי כמוך','לְפָצוּ מִי כָמֹכָה'),
('נא זכור לנו נסוך המים','נָא זְכָר לָמוֹ נִסּוּךְ הַמַּיִם'),
])
apply('sec9.json',[
('מי לזאת הנשקפה','לְזֹאת הַנִּשְׁקָפָה'),
('כערבים על יבלי','כַּעֲרָבִים עֲלֵי יִבְלֵי'),
('בת קול ישמע בעולם','בַּת קוֹל יִשָּׁמַע בָּעוֹלָם'),
('קול ולכל באי עולם','קוֹל וּלְכָל בָּאֵי הָעוֹלָם'),
('נדונים. והושיענו אלהי ישענו: גאה','נְדוֹנִים. גֵּאֶה'),
])

# ---- round 12: zemiros of motzaei Shabbos (IY 340-344, 347-348) ----
S=json.load(open('sec8.json'))
if not any(isinstance(x,str) and 'במוצאי יום מנוחה' in strip_map(N(x))[0] for t,x in S):
    from get import get
    cl=lambda s: N(re.sub('<[^>]+>','',s)).replace('\u05c3',':').strip()
    V=list(get("Siddur Sefard, Motzaei Shabbat , Melava Malka Zemirot").values())[0]
    H=list(get("Siddur Sefard, Motzaei Shabbat , Hamavdil").values())[0]
    pre=[['h','זמירות למוצאי שבת']]
    for i in [4,6,8,10]: pre.append(['t',cl(V[i])])
    pre.append(['t',' '.join(cl(V[i]) for i in range(12,21))])
    for i in [21,23]: pre.append(['t',cl(V[i])])
    pre.append(['t',' '.join(cl(V[i]) for i in range(24,46))])
    post=[['t',cl(H[2])],['t',' '.join(cl(V[i]) for i in range(46,66))]]
    k=[i for i,(t,x) in enumerate(S) if t=='title' and x.startswith('סדר הבדלה')][0]
    n=[i for i,(t,x) in enumerate(S) if t=='note' and 'אחר ההבדלה אומרים זמירות' in x][0]
    S[n:n+1]=post; S[k:k]=pre
    json.dump(S,open('sec8.json','w'),ensure_ascii=False); print('motzaei zemiros added')
S=json.load(open('sec8.json'))
for it in S:
    if isinstance(it[1],str) and 'נחלתינו]' in it[1]: it[1]=re.sub(r'\s*\[ס"א[^\]]*\]','',it[1])
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
apply('sec8.json',[('זרענו וכספנו ירבה כחול','זַרְעֵנוּ וּשְׁלוֹמֵנוּ יַרְבֶּה כַחוֹל')]*2)

# ---- round 12b: Atkinu + Azamer bishvachin (IY 231-232); Atkinu + Asader liseudasa + Chai Hashem (IY 283) ----
S=json.load(open('sec8.json'))
if not any(isinstance(x,str) and 'אזמר בשבחין' in strip_map(N(x))[0] for t,x in S):
    from get import get
    cl=lambda s: N(re.sub('<[^>]+>','',s)).replace('\u05c3',':').strip()
    A=list(get("Siddur Sefard, Shabbat Evening Meal, Atkinu Seudata").values())[0]
    D=list(get("Siddur Sefard, Shabbat Day Meal, Shabbat Day Kiddush").values())[0]
    day=[['t',cl(D[0])]]+[['t',cl(D[i])] for i in range(2,12)]+[['t',' '.join(cl(D[i]) for i in range(13,21))]]
    k=[i for i,(t,x) in enumerate(S) if t=='title' and x.startswith('קידושא רבא')][0]
    S[k+1:k+1]=day
    eve=[['t',cl(A[1]).replace('(','').replace(')','')]]+[['t',cl(A[i])] for i in range(9,25)]+[['small',cl(A[26])]]
    k=[i for i,(t,x) in enumerate(S) if t=='h' and x.startswith('זמירות לליל שבת')][0]
    S[k:k]=eve
    json.dump(S,open('sec8.json','w'),ensure_ascii=False); print('arizal zemiros added')
apply('sec8.json',[
('ומחמרא טבא. דבה תחדי','וּבְחַמְרָא טָבָא. דְּבֵיהּ תֶּחֱדֵי'),
('ומחמרא טבא, דבה תחדי','וּבְחַמְרָא טָבָא, דְּבֵיהּ תֶּחֱדֵי'),
('ויחוי לן','וְיַחֲזֵי לָן'),
('דמתאמר בלחישא','דְּאִתְאֲמַר בִּלְחִישָׁא'),
('יתיר יסגא','יַתִּיר יַסְגֵּי'),
])
S=json.load(open('sec8.json'))
for it in S:
    if isinstance(it[1],str) and '[ס"א' in it[1] and 'נַחֲלָתֵינוּ' in it[1]: it[1]=re.sub(r'\s*\[ס"א[^\]]*\]','',it[1])
    if isinstance(it[1],str) and 'יְדֹוָד' in it[1]: it[1]=it[1].replace('יְדֹוָד','יְהֹוָה')
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
apply('sec8.json',[
('יהי השבוע הבא. לנו ולכל ישראל לישועה','יְהִי הַשָּׁבוּעַ הַבָּא. לִישׁוּעָה'),
('וישמע בבית זה ובבתי כל ישראל. קול ששון וקול שמחה. קול חתן וקול כלה: קול מצהלות חתנים מחפתם ונערים ממשתה נגינתם:','וְיִשָּׁמַע בְּבַיִת זֶה. קוֹל שָׂשׂוֹן וְקוֹל שִׂמְחָה:'),
])

# ---- round 13: Eliyahu HaNavi per IY 348 (order, extra stanza), Ribon HaOlamim (IY 348-350) ----
S=json.load(open('sec8.json'))
R='אֵלִיָּהוּ הַנָּבִיא. אֵלִיָּהוּ הַתִּשְׁבִּי. אֵלִיָּהוּ הַגִּלְעָדִי. בִּמְהֵרָה יָבֹא אֵלֵינוּ עִם מָשִׁיחַ בֶּן דָּוִד:'
for i,(t,x) in enumerate(S):
    if isinstance(x,str) and strip_map(N(x))[0].startswith('אליהו הנביא. אליהו התשבי') and 'תַּצִּילֵנוּ מִפִּי' not in x:
        x=x.replace('בִּמְהֵרָה. בִּמְהֵרָה תּוֹצִיאֵנוּ','בִּמְהֵרָה. תּוֹצִיאֵנוּ')
        a=x.index('אַשְׁרֵי מִי שֶׁרָאָה'); b=x.index('כַּכָּתוּב הִנֵּה')
        ash=x[a:b].replace(R,'').strip(); kak=x[b:].strip()
        new='אִישׁ תִּשְׁבִּי תַּצִּילֵנוּ מִפִּי הָאֲרָיוֹת. תְּבַשְּׂרֵנוּ בְּשׂוֹרוֹת טוֹבוֹת. תְּשַׂמְּחֵנוּ בָּנִים עַל אָבוֹת. בְּמוֹצָאֵי שַׁבָּתוֹת:'
        S[i][1]=x[:a]+new+' '+R+' '+kak+' '+R+' '+ash+' '+R
        if not any('חֲשׂוּכִים מִכָּל' in y for _,y in S if isinstance(y,str)):
            from get import get
            V=list(get("Siddur Sefard, Motzaei Shabbat , Melava Malka Zemirot").values())[0]
            rb=N(re.sub('<[^>]+>','',V[84])).replace('\u05c3',':').strip()
            rb=re.sub(r'\s*\(כשחל[^)]*\)\s*',' (כשחל יום טוב באמצע השבוע אין אומרים רק "ימי המעשה") ',rb)
            S[i+1:i+1]=[['t','בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ: יְהֹוָה צְבָאוֹת עִמָּנוּ מִשְׂגָּב לָנוּ אֱלֹהֵי יַעֲקֹב סֶלָה:'],
                        ['note','יותר נכון לומר "רבון העולמים", כי הוא נזכר בירושלמי ובפוסקים (אישי ישראל).'],['t',rb]]
        print('eliyahu fixed'); break
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
apply('sec8.json',[('וכל היועץ עלינו ועל עמך בית ישראל עצה טובה','וְכָל הַיּוֹעֵץ עַל עַמְּךָ בֵּית יִשְׂרָאֵל עֵצָה טוֹבָה')])
S=json.load(open('sec8.json'))
for it in S:
    if isinstance(it[1],str) and 'חֲשׁוּכִים מִכָּל חֵטְא' in it[1]: it[1]=it[1].replace('חֲשׁוּכִים מִכָּל חֵטְא','חֲשׂוּכִים מִכָּל חֵטְא')
json.dump(S,open('sec8.json','w'),ensure_ascii=False)

# ---- round 16: letter-by-letter findings (agent A, IY 211-237) ----
apply('sec8.json',[
('עד אין חקר נסים ונפלאות','עַד אֵין חֵקֶר וְנִפְלָאוֹת'),
('רם ונשא','רָם וְנִשָּׂא'),
('כדת וכראוי וכנכון','כַּדָּת כָּרָאוּי וְכַנָּכוֹן'),
('וזעיר אנפין ועתיקא קדישא','וּזְעֵיר אַנְפִּין וְעַתִּיקָא קַדִּישָׁא'),
('דיתעטר כלא','דְּיִתְעַטֵּר כֹּלָּא'),
('המחכים לבנין אריאל','הַמְחַכִּים בְּבִנְיַן אֲרִיאֵל'),
('ביום השבת שישו ושמחו','בְּיוֹם הַשַּׁבָּת קוֹדֶשׁ שִׂישׂוּ וְשִׂמְחוּ'),
('ושמחים לשמרו','שְׂמֵחִים לְשָׁמְרוֹ'),
('נוטרי יום השביעי','נוֹטְרֵי לַיּוֹם הַשְּׁבִיעִי'),
('אלהי ישראל הבה תמים','אֱלֹהֵי יִשְׂרָאֵל אַהֲבַת תָּמִים'),
('ולערוך כמה מינים','וְלַעֲרוֹךְ בּוֹ כַּמָּה מִינִים'),
('יינות מבשמים','יֵינוֹת מְבֻשָּׂמִים'),
('חפציך בו אסורים','חֲפָצֶיךָ אֲסוּרִים'),
('במעמד סיני','בְּמַעֲמַד הַר סִינַי'),
('בזמיר ושבחה','בְּזֶמֶר וּשְׁבָחָה'),
('ולשדך הבנות','וּלְשַׁדֵּךְ הַבָּנוֹת'),
('הלוכך תהא','הִלּוּכָךְ תְּהֵא'),
])
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str) and '\u05b0\u05b0' in it[1]: it[1]=it[1].replace('\u05b0\u05b0','\u05b0'); ch+=1
        if isinstance(it[1],str) and 'חֶלְקְך ' in it[1]: it[1]=it[1].replace('חֶלְקְך ','חֶלְקְךָ ')
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False); print(f,'double sheva fixed in',ch)

# ---- round 16b: "משיב הרוח ומוריד הטל" (AE, Tefilas Eliyahu BB, MRK citing Biur HaGra Sefer Yetzira) ----
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str) and it[0]!='note':
            c=strip_map(N(it[1]))[0]
            if 'מוריד הטל' in c and 'משיב הרוח ומוריד הטל' not in c:
                new=re.sub('מוֹרִיד הַטָּל','מַשִּׁיב הָרוּחַ וּמוֹרִיד הַטָּל',it[1])
                if new!=it[1]: it[1]=new; ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False); print(f,'mashiv haruach umorid hatal',ch)
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str) and it[0]!='note':
            x=N(it[1]); c=strip_map(x)[0]
            if 'מוריד הטל' in c and 'משיב הרוח ומוריד הטל' not in c:
                new=x.replace(N('מוֹרִיד הַטָּל'),N('מַשִּׁיב הָרוּחַ וּמוֹרִיד הַטָּל'))
                if new!=x: it[1]=new; ch+=1
            if 'חקר נסים ונפלאות' in c.replace('־',' '):
                it[1]=re.sub(N('חֵקֶר')+r'\s*'+N('נִסִּים')+r'\s*','חֵקֶר ',N(it[1])); ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False); print(f,'fixed',ch)
apply('sec6.json',[('חקר נסים ונפלאות','חֵקֶר וְנִפְלָאוֹת')])
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str) and it[0]=='note' and it[1].startswith('בקיץ:'):
            x=N(it[1]); new=x.replace('בקיץ: '+N('מוֹרִיד הַטָּל'),'בקיץ: '+N('מַשִּׁיב הָרוּחַ וּמוֹרִיד הַטָּל'))
            if new!=x: it[1]=new; ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False); print(f,'kayitz fixed',ch)

# ---- round 17: letter-by-letter findings (agent C, sec9) ----
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if not isinstance(it[1],str) or it[0]=='note': continue
        x=N(it[1]); y=x
        y=y.replace(N('נַעֲשָׂה לְפָנֶיךָ'),N('נַעֲשֶׂה לְפָנֶיךָ')).replace(N('נַעֲשָׂה וְנַקְרִיב'),N('נַעֲשֶׂה וְנַקְרִיב')).replace(N('נַעֲשָׂה בְרָצוֹן'),N('נַעֲשֶׂה בְרָצוֹן'))
        y=y.replace(N('הַשָׁבוּעוֹת'),N('הַשָּׁבוּעוֹת')).replace(N('הַשָׁבוּעות'),N('הַשָּׁבוּעוֹת'))
        y=y.replace(' וֹ)',' וּ)').replace(N('הֲמוֹן צִבְאוֹת'),N('הֲמוֹן צְבָאוֹת')).replace('ַַ','ַ').replace('ִִ','ִ').replace('\u0592','')
        if y!=x: it[1]=y; ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False); print(f,'round17 global',ch)
apply('sec9.json',[
('ויפארו וישוררו וירוממו','וִיפָאֲרוּ וִירוֹמְמוּ'),
('שמך מלכנו תמיד. כי לך','שִׁמְךָ מַלְכֵּנוּ כִּי לְךָ'),
('ונקדישך','וְנַקְדִּישְׁךָ'),
('כבוד ה׳ ממקומו','כְּבוֹד יְהֹוָה מִמְּקוֹמוֹ'),
('הלכות שבת','הִלְכוֹת שַׁבָּת'),('הלכות שבת','הִלְכוֹת שַׁבָּת'),
('שלש שעות','שָׁלֹשׁ שָׁעוֹת'),('תחיש לתשועות','תָּחִישׁ לִתְשׁוּעוֹת'),
('טורחת כל מששה לשבת','טוֹרַחַת כֹּל מִשִּׁשָּׁה לַשַּׁבָּת'),
('נשיה לקימה','נְשִׁיָּה לְקַיְּמָה'),('צמחים לגשמה','צְמָחִים לְגָשְׁמָה'),
('שמך בכל הארץ','שִׁמְךָ בְּכָל הָאָרֶץ'),
('שבע מסלעם','שׂוֹבַע מִסָּלְעָם'),
('בכל דרכיו','בְּכָל דְּרָכָיו'),('בכל מעשיו','בְּכָל מַעֲשָׂיו'),
('איתן הנזרק','אֵיתָן הַנִּזְרָק'),('בן הנעקד','בֵּן הַנֶּעֱקַד'),('גבור הנאבק','גִּבּוֹר הַנֶּאֱבַק'),
('והוא לך כסגן','וְהוּא לְךָ כְּסֶגֶן'),('דברות הנתונות','דִּבְּרוֹת הַנְּתוּנוֹת'),
('חפוי יריעות ענן אש','חִפּוּי יְרִיעוֹת וַעֲנַן אֵשׁ'),('מחתת אש','מַחְתַּת אֵשׁ'),
('קדושים משלכים','קְדוֹשִׁים מֻשְׁלָכִים'),('רבוא רבבן','רִבּוֹ רִבְבָן'),
('עירך השרופה באש:','עִירְךָ הַשְּׂרוּפָה בָאֵשׁ. הוֹשַׁע נָא:'),
('ככיור אש:','כְּכִיּוֹר אֵשׁ. הוֹשַׁע נָא:'),
('תן לרצות ארצך','תֵּן לִרְצוֹת אַרְצָךְ'),('דוד כערכך','דּוֹד כְּעֶרְכְּךָ'),
('בזרעו על כל מים','בְּזָרְעוֹ עַל כָּל מָיִם'),('להורו לשחטו','לְהוֹרוֹ לְשָׁחֲטוֹ'),
('הללו שאנו מדליקין','הַלָּלוּ אֲנַחְנוּ מַדְלִיקִין'),
('שמונת ימי החנכה','שְׁמוֹנַת יְמֵי חֲנֻכָּה'),
('על נסיך ועל נפלאותיך ועל ישועתך','עַל נִסֶּיךָ וְעַל יְשׁוּעָתֶךָ וְעַל נִפְלְאוֹתֶיךָ'),
('כרות קומת ברוש','כְּרוֹת קוֹמַת בְּרוֹשׁ'),
])
S=json.load(open('sec9.json'))
for it in S:
    if isinstance(it[1],str) and 'ה׳' in it[1] and it[0]!='note' and ('הַגְּדֻלָּה' in it[1] or 'הגדלה' in strip_map(N(it[1]))[0]):
        it[1]=it[1].replace('ה׳','יְהֹוָה')
    if it[0]=='note' and 'כהושעת אדם' in it[1]:
        it[1]=it[1].replace('והודע למו','והודה למו').replace('לא נגמר','לא נמר').replace('יופי לך מקלסים','יופי לך מזבח מקלסים').replace('הושעה נא','הושיעה נא')
json.dump(S,open('sec9.json','w'),ensure_ascii=False)
# IY p.227 (leil Shabbos amida): no separate "יהיו לרצון" before "אלהי נצור"
S=json.load(open('sec8.json'))
k=[i for i,(t,x) in enumerate(S) if t=='h' and x.startswith('שמונה עשרה לליל שבת')][0]
for i in range(k,k+60):
    c=strip_map(N(S[i][1]))[0] if isinstance(S[i][1],str) else ''
    if c.startswith('יהיו לרצון') and strip_map(N(S[i+1][1]))[0].startswith('אלהי נצ'):
        del S[i]; print('yihyu removed leil shabbos'); break
json.dump(S,open('sec8.json','w'),ensure_ascii=False)

# ---- round 18: findings of agent D (sec10, IY 392-473) ----
apply('sec10.json',[
('מעמך ומעירך ומארצך ומנחלתך','מֵעַמְּךָ וּמֵעִירְךָ וּמִנַּחֲלָתֶךָ'),
('מה צדקנו. מה ישועתנו','מַה צִּדְקֵנוּ. מַה יִּשְׁעֵנוּ'),
('וחיה. ונאמר שובו שובו','וְחָיָה. שׁוּבוּ שׁוּבוּ'),
]+[('מחל לעונותינו','מְחַל לַעֲוֹנוֹתֵינוּ')]*6+[('וטוב יהיה בעיניך','וְטוֹב בְּעֵינֶיךָ')]*3)
S=json.load(open('sec10.json')); n1=n2=n3=0
ZK=' (זֶה קָרְבַּן שַׁבָּת וְקָרְבַּן הַיּוֹם כָּאָמוּר)'
for it in S:
    if not isinstance(it[1],str) or it[0]=='note': continue
    x=N(it[1]); c=strip_map(x)[0]
    if 'על עלת התמיד ונסכה' in c and 'זה קרבן שבת' not in c:
        j=x.rfind(N('וְנִסְכָּהּ')); 
        if j>=0: e=j+len(N('וְנִסְכָּהּ')); x=x[:e]+ZK+x[e:]; n1+=1
    a=N('(אֶת־יוֹם הַשַּׁבָּת הַזֶּה וְ) אֶת יוֹם הַכִּפֻּרִים')
    if a in x: x=x.replace(a,'אֶת יוֹם (לשבת: '+N('הַשַּׁבָּת הַזֶּה לִקְדֻשָּׁה וְלִמְנוּחָה וְאֶת יוֹם')+') '+N('הַכִּפֻּרִים')); n2+=1
    y=re.sub(r'(^|[\s(\[])ועל(?=\s)',r'\1וְעַל',x); y=re.sub(r'(^|[\s(\[])על(?=\s)',r'\1עַל',y)
    if y!=x: n3+=1; x=y
    it[1]=x
json.dump(S,open('sec10.json','w'),ensure_ascii=False); print('round18',n1,n2,n3)

# ---- round 19: findings of agent B (sec8 from shacharis, IY 238-350) ----
S=json.load(open('sec8.json')); rm=0; i=0
while i<len(S)-1:
    a=strip_map(N(S[i][1]))[0] if isinstance(S[i][1],str) else ''
    b=strip_map(N(S[i+1][1]))[0] if isinstance(S[i+1][1],str) else ''
    if a.startswith('יהיו לרצון') and b.startswith('אלהי נצ') and len(a)<70: del S[i]; rm+=1; continue
    i+=1
for it in S:
    if isinstance(it[1],str) and it[0]!='note':
        x=N(it[1])
        for a,b in [('בְּאַהֲבָהַשַּׁבָּתוֹת','בְּאַהֲבָה שַׁבָּתוֹת'),('אֱלהֵינוּ','אֱלֹהֵינוּ'),('אֱלהָיִךְ','אֱלֹהָיִךְ'),('הַזִכָּרוֹן','הַזִּכָּרוֹן'),('שָׂשׁוֹן','שָׂשׂוֹן'),('שְׂשׁוֹנִי','שְׂשׂוֹנִי'),('מְבַשֵׂר','מְבַשֵּׂר'),('בְּשׁוֹרוֹת','בְּשׂוֹרוֹת'),('בְּשׁוֹרָה','בְּשׂוֹרָה'),('מִיַעֲקֹב','מִיַּעֲקֹב'),('הַמַּבְדִיל','הַמַּבְדִּיל'),('מְכֻבַּד','מְכֻבָּד'),('שֶׁלּא','שֶׁלֹּא'),('בְּמִצְוֺתֶךָ','בְּמִצְוֹתֶיךָ'),('סֶלָּה','סֶלָה')]:
            x=x.replace(N(a),N(b))
        it[1]=x
json.dump(S,open('sec8.json','w'),ensure_ascii=False); print('round19 yihyu removed',rm)
apply('sec8.json',[
('במדת הרחמים','בְּמִדַּת רַחֲמִים'),
('חיין בטיבו','חַיִּין בְּטִיבוּתָא'),('ומקמי דיקר','וּמִקַּמָּא דִּיקַר'),
('האמת והצדק','הָאֱמֶת וָצֶדֶק'),
('לא יפסוק ודי לא יבטול','לָא יִפְסוּק וְדִי לָא יִבְטוּל'),('לא יפסוק ודי לא יבטול','לָא יִפְסוּק וְדִי לָא יִבְטוּל'),
('ולכל מאן','וּלְכָל מָאן'),('ויסגי יומיכון','וְיַסְגֵּא יוֹמֵיכוֹן'),
('ופת לאורחים','וּפַת לָאוֹרְחִים'),('ישלם שכרם','יְשַׁלֵּם שְׂכָרָם'),('חיים ארוכים','חַיִּים אֲרוּכִים'),
('לפרנסה טובה ולכלכלה','לְפַרְנָסָה וּלְכַלְכָּלָה'),('ולכלכלה. לחיים ולשלום','וּלְכַלְכָּלָה. לְחַיִּים טוֹבִים וּלְשָׁלוֹם'),('ולכלכלה, לחיים ולשלום','וּלְכַלְכָּלָה, לְחַיִּים טוֹבִים וּלְשָׁלוֹם'),
('שוכן מרומים','שׁוֹכֵן מְרוֹמִים'),('קלו מאריות','קַלּוּ וּמֵאֲרָיוֹת'),('ויקום נקמת','וְיִנְקוֹם לְעֵינֵינוּ נִקְמַת'),
('כבוד ה׳ ממקומו','כְּבוֹד יְהֹוָה מִמְּקוֹמוֹ'),
('ומזונא רויחי','וּמְזוֹנָא רְוִיחָא'),('ועל תלמידיהון','וְעַל תַּלְמִידֵיהוֹן'),
('לסעודתא, בצפרא','לִסְעוּדָתָא, בְּצַפְרָא'),('נהורה ישרי','נְהוֹרָא יִשְׁרֵי'),('כדובשא','כְּדוּבְשָׁא'),('עמיקא טמירא','עֲמִיקָא וּטְמִירָא'),
('וארון עוזך','וַאֲרוֹן עֻזֶּךָ'),
('במאכלות ערבות','בְּמַאַכְלֵי עֲרֵבוֹת'),('ובשפל','וּבַשָּׁפֶל'),('כשמש לו','כַּשֶּׁמֶשׁ לוֹ'),('כדת מחללו','כַּדָּת מֵחַלְּלוֹ'),
('ואם יצא חובת','וְאִם יָצָא חוֹבַת'),('לאל אדון מחוללו','אֶל אֵל אָדוֹן מְחוֹלְלוֹ'),('כתר הלומים','כֶּתֶר הִלּוּמִים'),('בהם לו למשחה','בָּהֶם לְמָשְׁחָה'),
('חזי חילי','חֲזוּ חֵילִי'),('כלבין דחציפין','כַּלְבִּין דַּחֲצִיפִין'),('לבטלא לכל קליפין','לְבַטָּלָא בְּכָל קְלִיפִין'),('בחדותא דזעיר','בְּחֶדְוָתָא דִּזְעֵיר'),
('וארחותיו יצליח','וְאָרְחוֹתָיו יַצְלִיחַ'),('לעשות הרג רב','לַעֲשׂוֹת הֶרֶג רָב'),('באדום וערב','בַּאֲרָם וַעֲרָב'),('עברי ארח','עוֹבְרֵי אֹרַח'),
('יבא משיחי','יָבֹא מְשִׁיחִי'),('כן תהיה לנו','כֵּן תִּהְיֶה לָּנוּ'),
('עבור תעבור','עָבוֹר תַּעֲבוֹר'),('אלוהי עשי','אֱלוֹהַּ עֹשָׂי'),('מדלות תבצעני','מִדַּלּוּת תְּבַצְּעֵנִי'),
('לפני בא יום','לִפְנֵי בּוֹא יוֹם'),('קוממיות','קוֹמְמִיּוּת'),
('רבון העולמים אב הרחמים','רִבּוֹן הָעוֹלָמִים אַב הָרַחֲמִים'),
])

# ---- round 20: MR 26 – after the Tamid parsha say "והפשיט ... ריח ניחוח" (Lev 1:6-9); found via MRK siddur ----
S=json.load(open('sec2.json'))
if not any(isinstance(x,str) and 'והפשיט את' in strip_map(N(x))[0] for t,x in S):
    from pas import verses
    PP=lambda ref: ' '.join(N(x).replace('ׇ','ָ').replace('׃',':') for x in verses(ref))
    k=[i for i,(t,x) in enumerate(S) if isinstance(x,str) and 'ושחט אתו על ירך' in strip_map(N(x))[0]][0]
    S[k+1:k+1]=[['note','אחר פרשת התמיד אומר פסוקי "והפשיט" עד "ריח ניחוח" (מעשה רב סי׳ יב).'],['pasuk',PP('Leviticus 1:6-9')]]
    json.dump(S,open('sec2.json','w'),ensure_ascii=False); print('vehifshit added')

# ---- round 21: vocalize hoshana of Shabbos "כהושעת אדם" per IY 580-581; Ki eshmera from Sefaria ----
KA=('כְּהוֹשַׁעְתָּ אָדָם יְצִיר כַּפֶּיךָ לְגוֹנְנָה. בְּשַׁבַּת קֹדֶשׁ הִמְצֵאתוֹ כֹּפֶר וַחֲנִינָה. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ גּוֹי מְצֻיָּן מְקַוִּים חֹפֶשׁ. דֵּעָה כִּוְּנוּ לָבוּר שְׁבִיעִי לְנֹפֶשׁ. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ הָעָם נִהַגְתָּ כַּצֹּאן לְהַנְחוֹת. וְחֹק שַׂמְתָּ בְּמָרָה עַל מֵי מְנוּחוֹת. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ זְבוּדֶיךָ בְּמִדְבַּר סִין בַּמַּחֲנֶה. חָכְמוּ וְלָקְטוּ בַּשִּׁשִּׁי לֶחֶם מִשְׁנֶה. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ טְפוּלֶיךָ הוֹרוּ הֲכָנָה בְּמַדָּעָם. יִשַּׁר כֹּחָם וְהוֹדָה לָמוֹ רוֹעָם. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ כֻּלְכְּלוּ בְּעֹנֶג מָן הַמְשֻׁמָּר. לֹא הָפַךְ עֵינוֹ וְרֵיחוֹ לֹא נָמָר. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ מִשְׁפְּטֵי מַשְׂאוֹת שַׁבָּת גָּמָרוּ. נָחוּ וְשָׁבְתוּ רְשֻׁיּוֹת וּתְחוּמִים שָׁמָרוּ. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ סִינַי הֻשְׁמְעוּ בְּדִבּוּר רְבִיעִי. עִנְיַן זָכוֹר וְשָׁמוֹר לְקַדֵּשׁ שְׁבִיעִי. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ פֻּקְּדוּ יְרִיחוֹ שֶׁבַע לְהַקֵּף. צָרוּ עַד רִדְתָּהּ בַּשַּׁבָּת לְתַקֵּף. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ קֹהֶלֶת וְעַמּוֹ בְּבֵית עוֹלָמִים. רִצּוּךָ בְּחָגְגָם שִׁבְעָה וְשִׁבְעָה יָמִים. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ שָׁבִים עוֹלֵי גוֹלָה לְפִדְיוֹם. תּוֹרָתְךָ בְּקָרְאָם בֶּחָג יוֹם יוֹם. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ מְשַׂמְּחֶיךָ בְּבִנְיַן שֵׁנִי הַמְחֻדָּשׁ. נוֹטְלִין לוּלָב כָּל שִׁבְעָה בַּמִּקְדָּשׁ. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ חִבּוּט עֲרָבָה שַׁבָּת מַדְחִים. מֻרְבִּיּוֹת מוֹצָא לִיסוֹד מִזְבֵּחַ מַנִּיחִים. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ בְּרַכּוֹת וַאֲרֻכּוֹת וּגְבוֹהוֹת מְעַלְּסִים. בִּפְטִירָתָן יֹפִי לְךָ מִזְבֵּחַ מְקַלְּסִים. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ מוֹדִים וּמְיַחֲלִים וְלֹא מְשַׁנִּים. כֻּלָּנוּ אָנוּ לְיָהּ וְעֵינֵינוּ לְיָהּ שׁוֹנִים. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ יֶקֶב מַחֲצָבֶיךָ סוֹבְבִים בְּרַעֲנָנָה. רוֹנְנִים אֲנִי וָהוֹ הוֹשִׁיעָה נָּא. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ חֵיל זְרִיזִים מְשָׁרְתִים בִּמְנוּחָה. קָרְבַּן שַׁבָּת כָּפוּל עוֹלָה וּמִנְחָה. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ לְוִיֶּיךָ עַל דּוּכָנָם לְהַרְבָּת. אוֹמְרִים מִזְמוֹר שִׁיר לְיוֹם הַשַּׁבָּת. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ נִחוּמֶיךָ בְּמִצְוֹתֶיךָ תָּמִיד יִשְׁתַּעְשְׁעוּן. וּרְצֵם וְהַחֲלִיצֵם בְּשׁוּבָה וָנַחַת יִוָּשֵׁעוּן. כֵּן הוֹשַׁע נָא: '
'כְּהוֹשַׁעְתָּ שְׁבוּת שִׁבְטֵי יַעֲקֹב. תָּשׁוּב וְתָשִׁיב שְׁבוּת אָהֳלֵי יַעֲקֹב. וְהוֹשִׁיעָה נָּא: '
'כְּהוֹשַׁעְתָּ שׁוֹמְרֵי מִצְוֹת וְחוֹכֵי יְשׁוּעוֹת. אֵל לְמוֹשָׁעוֹת. וְהוֹשִׁיעָה נָּא:')
S=json.load(open('sec9.json'))
for i,it in enumerate(S):
    if it[0]=='note' and 'כהושעת אדם' in it[1]:
        S[i:i+1]=[['t','אֲנִי וָהוֹ הוֹשִׁיעָה נָּא:'],['t',KA]]; print('kehoshata vocalized'); break
json.dump(S,open('sec9.json','w'),ensure_ascii=False)
S=json.load(open('sec8.json'))
ks=[i for i,(t,x) in enumerate(S) if t=='note' and x.startswith('כי אשמרה שבת')]
if ks:
    import sys; sys.path.insert(0,'/home/claude/sef')
    from get import get
    D=list(get("Siddur Sefard, Shabbat Day Meal, Zemirot").values())[0]
    cl=lambda s: N(re.sub('<[^>]+>','',s)).replace('\u05c3',':').strip()
    k=ks[0]; e=k
    while e<len(S) and S[e][0]=='note' and not S[e][1].startswith('* * *'): e+=1
    S[k:e]=[['t',cl(D[i])] for i in range(36,42)]
    json.dump(S,open('sec8.json','w'),ensure_ascii=False); print('ki eshmera vocalized',e-k)

# ---- round 22: findings of agents E (sec1-3) and G (sec6-7) ----
apply('sec1.json',[('שנשבעת לו בהר','שֶׁנִּשְׁבַּעְתָּ לוֹ בְּהַר')])
apply('sec2.json',[
('מתכסה בטלית','מִתְכַּסֶּה בְּטַלִּית'),('ולטלית נאה','וּלְטַלִּית נָאֶה'),('ארבע פרשיות','אַרְבַּע פַּרְשִׁיּוֹת'),
('פרס בשחרית','פְּרַס בְּשַׁחֲרִית'),('ומחזירן למכתשת','וּמַחֲזִירָם לְמַכְתֶּשֶׁת'),('וטעונה הפשט','וּטְעוּנָה הַפְשֵׁט'),
('שלש מאות וששים ושמונה','שְׁלֹשׁ מֵאוֹת וְשִׁשִּׁים וּשְׁמוֹנָה'),('שלש מאות וששים וחמשה','שְׁלֹשׁ מֵאוֹת וְשִׁשִּׁים וַחֲמִשָּׁה'),
('בו את הצפרן','בּוֹ אֶת הַצִּפֹּרֶן'),
])
apply('sec7.json',[('וחסרונן','וְחֶסְרוֹנָם'),('ואילנות טובות','וְאִילָנוֹת טוֹבִים')])
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str) and it[0]!='note':
            x=N(it[1]); y=x.replace(N('מְחַיֶּה מֵתִים אַתָּה'),N('מְחַיֵּה מֵתִים אַתָּה')).replace(':מִקַּל',': מִקַּל')
            if y!=x: it[1]=y; ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False)
S=json.load(open('sec6.json'))
for i,(t,x) in enumerate(S):
    if t=='t' and x.rstrip().endswith('וְ...') and 'חוֹנַנְתָּ' in N(x) and i>0 and S[i-1][0]=='note':
        nxt=N(S[i+1][1]); m=re.search(N('בִּינָה')+r':?\s*',nxt)
        if m:
            head=nxt[:m.end()].strip(); tail=nxt[m.end():].strip()
            note=S[i-1]; body=x.rstrip()[:-len('וְ...')].rstrip()
            S[i-1:i+2]=[['t',head],note,['t',body+' וְ'],['t',tail]]
            print('ata chonantanu moved'); break
json.dump(S,open('sec6.json','w'),ensure_ascii=False)

# ---- round 23: findings of agent F (sec4-5) ----
for f in ['sec4.json','sec6.json','sec9.json','sec10.json']:
    S=json.load(open(f)); rm=0; i=0
    while i<len(S)-1:
        a=strip_map(N(S[i][1]))[0] if isinstance(S[i][1],str) else ''
        b=strip_map(N(S[i+1][1]))[0] if isinstance(S[i+1][1],str) else ''
        if S[i][0]!='note' and a.startswith('יהיו לרצון') and b.startswith('אלהי נצ') and len(a)<70: del S[i]; rm+=1; continue
        i+=1
    if rm: json.dump(S,open(f,'w'),ensure_ascii=False); print(f,'yihyu removed',rm)
apply('sec4.json',[('וליראה את שמך','וּלְיִרְאָה שְׁמֶךָ'),('וצדקנו במשפט','וְצַדְּקֵנוּ בַּמִּשְׁפָּט'),('ברכנו בברכה','בָּרְכֵנוּ בַּבְּרָכָה')])
apply('sec6.json',[('וצדקנו במשפט','וְצַדְּקֵנוּ בַּמִּשְׁפָּט')]*2)
apply('sec5.json',[
('שאין אנו עזי','שֶׁאֵין אֲנַחְנוּ עַזֵּי'),('ומקטרגנו','וּמְקַטְרִיגֵנוּ'),
('אבינו אב הרחמן','אָבִינוּ הָאָב הָרַחֲמָן'),
('חיין בטיבו','חַיִּין בְּטִיבוּתָא'),('ומקמי דיקר','וּמִקַּמָּא דִּיקַר'),
('ולחסד ולרחמים ולרצון','וּלְחֶסֶד לְרַחֲמִים וּלְרָצוֹן'),
('מי שגמלך טוב הוא יגמלך','מִי שֶׁגְּמָלְךָ כָּל טוֹב הוּא יִגְמָלְךָ'),
('הנתונים בצרה ובשביה','הַנְּתוּנִים בְּצָרָה וּבְשִׁבְיָה'),
('סגיא דמשבחין','סַגִּיא דִּי מְשַׁבְּחִין'),
('בעת שיעלה רצון','בְּעֵת שֶׁתַּעֲלֶה רָצוֹן'),
('אל תעש עמנו','אַל תַּעַשׂ עִמָּנוּ'),('כצאן לטבח','כַּצֹּאן לַטֶּבַח'),('אב הרחמים הוא ירחם','אַב הָרַחֲמִים הוּא יְרַחֵם'),
('תלויות: הושיענו','תְלוּיוֹת: הוֹשִׁיעֵנוּ'),('סליחות אנא','סְלִיחוֹת אָנָּא'),
('טובך הושיענו','טוּבְךָ הוֹשִׁיעֵנוּ'),('אבותינו והושיענו','אֲבוֹתֵינוּ וְהוֹשִׁיעֵנוּ'),('שומע תפלת כל פה','שׁוֹמֵעַ תְּפִלַּת כָּל פֶּה'),
('שבינו ואל תשפוך','שִׁבְיֵנוּ וְאַל תִּשְׁפּוֹךְ'),('באהבה ואומרים','בְּאַהֲבָה וְאוֹמְרִים'),('ואם לא למעננו','וְאִם לֹא לְמַעֲנֵנוּ'),
('מושבותיהם','מוֹשְׁבוֹתֵיהֶם'),
])
S=json.load(open('sec5.json'))
for it in S:
    if isinstance(it[1],str) and it[0]!='note': it[1]=N(it[1]).replace(N('אֱלהֵינוּ'),N('אֱלֹהֵינוּ'))
json.dump(S,open('sec5.json','w'),ensure_ascii=False)

# ---- round 24: two more kaparos versions per IY p.438 ----
S=json.load(open('sec10.json'))
if not any(isinstance(x,str) and 'חֲלִיפַתְכֶן' in x for t,x in S):
    k=[i for i,(t,x) in enumerate(S) if t=='note' and x.startswith('לנקבה אחת')][0]
    S[k+2:k+2]=[['note','מי שמסבב לשתי נקבות או יותר:'],
     ['t','זֹאת חֲלִיפַתְכֶן. זֹאת תְּמוּרַתְכֶן. זֹאת כַּפָּרַתְכֶן. זֹאת הַתַּרְנְגֹלֶת תֵּלֵךְ לְמִיתָה. וְאַתֶּן תִּכָּנַסְנָה וְתֵלַכְנָה לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:'],
     ['note','אשה מעוברת לעצמה:'],
     ['t','אֵלּוּ חֲלִיפוֹתֵינוּ. אֵלּוּ תְּמוּרוֹתֵינוּ. אֵלּוּ כַּפָּרוֹתֵינוּ. אֵלּוּ הַתַּרְנְגוֹלִים יֵלְכוּ לְמִיתָה. וַאֲנַחְנוּ נִכָּנֵס וְנֵלֵךְ לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם:']]
    json.dump(S,open('sec10.json','w'),ensure_ascii=False); print('kaparos added')

# ---- round 25: doubtful nikud resolved from the 300-dpi embedded scans (resolved_AB.md, resolved_CG.md) ----
def _res(fn):
    out={}
    for ln in open(fn,encoding='utf8'):
        if ln.startswith('#') or '| DIFFERENT' not in ln: continue
        p=[z.strip() for z in ln.split('|')]
        if len(p)<6: continue
        sec=p[0]; con=p[2].replace('consonants:','').strip(); iy=p[4].replace('IY:','').strip()
        if not con or '?' in iy or '(' in iy or '(' in con or 'הגשם' in con: continue
        out.setdefault(sec,[]).append((con,iy))
    return out
import os
for fn in ['resolved_AB.md','resolved_CG.md']:
    if not os.path.exists(fn): continue
    R=_res(fn)
    for sec,fx in R.items():
        files=[sec+'.json']+(['sec6.json'] if sec=='sec4' else [])
        for f in files:
            if os.path.exists(f): apply(f,fx)
for f in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str):
            x=N(it[1]); y=x.replace(N('וּמוֹרִיד הַגֶּשֶׁם'),N('וּמוֹרִיד הַגָּשֶׁם'))
            if y!=x: it[1]=y; ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False)

# ---- round 26: findings K (sec11) and L (second pass sec4/sec7); Nachem; sheva brachos order; tefilas haderech verse ----
for fn in ['findings_K.md','findings_L.md']:
    if os.path.exists(fn):
        for sec,fx in _res(fn).items():
            for f in [sec+'.json']+(['sec6.json'] if sec=='sec4' else []): apply(f,fx)
S=json.load(open('sec11.json'))
for it in S:
    if isinstance(it[1],str): it[1]=it[1].replace('\u0592','')
ks=[i for i,(t,x) in enumerate(S) if t=='h' and x.startswith('שבע ברכות')]
if ks:
    k=ks[0]; g=[i for i in range(k+1,k+10) if isinstance(S[i][1],str) and 'פרי הגפן' in strip_map(N(S[i][1]))[0]]
    if g and g[0]>k+1:
        it=S.pop(g[0]); S.insert(k+1,it); S.insert(k+1,['note','תחת החופה מברך תחילה על הכוס (אישי ישראל); בברכת המזון מברך "בורא פרי הגפן" באחרונה.'])
if not any(isinstance(x,str) and 'בטחו ביהוה עדי' in strip_map(N(x))[0] for t,x in S):
    from pas import verses
    PP=lambda ref: ' '.join(N(x).replace('ׇ','ָ').replace('׃',':') for x in verses(ref))
    k=[i for i,(t,x) in enumerate(S) if isinstance(x,str) and strip_map(N(x))[0].startswith('אתה סתר לי')][0]
    S.insert(k+1,['pasuk',PP('Isaiah 26:4')])
json.dump(S,open('sec11.json','w'),ensure_ascii=False)
S=json.load(open('sec6.json'))
if not any(isinstance(x,str) and 'אבלי ציון' in strip_map(N(x))[0] for t,x in S):
    import sys; sys.path.insert(0,'/home/claude/sef')
    from get import get
    V=list(get("Siddur Ashkenaz, Weekday, Minchah, Amida, Rebuilding Jerusalem").values())[0]
    nz=N(re.sub('<[^>]+>','',V[2])).replace('\u0592','').replace('\u05bd','').strip()
    k=[i for i,(t,x) in enumerate(S) if isinstance(x,str) and strip_map(N(x))[0].startswith('ולירושלים')][0]
    S[k+1:k+1]=[['note','במנחה של תשעה באב אומר כאן "נחם", וחותם "מנחם ציון ובונה ירושלים":'],['small',nz]]
    json.dump(S,open('sec6.json','w'),ensure_ascii=False); print('nachem added')
apply('sec6.json',[('עובדי פסילים','עוֹבְדֵי זָרִים'),('ויטילו את','וַיָּטִילוּ אֶת'),('והשוממה. האבלה','וְהַשּׁוֹמֵמָה. הָאֲבֵלָה'),('והשוממה מאין','וְהַשּׁוֹמֵמָה מֵאֵין')])

# ---- round 27: yaaleh veyavo of Yom Tov without "זמן חרותנו" etc. (IY 374) – ONLY in the lines right after ya'aleh veyavo ----
S=json.load(open('sec9.json'))
for i,(t,x) in enumerate(S):
    if isinstance(x,str) and 'יעלה ויב' in strip_map(N(x))[0] and i>100:
        for j in range(i+1,i+6):
            y=N(S[j][1]); c=strip_map(y)[0]
            if c.startswith(('לפסח','לשבועות','סוכות','לסוכות','לשמ')):
                m=re.search(N('הַזֶּה'),y)
                if m and 'זמן' in c: S[j][1]=y[:m.end()]+':'
        break
json.dump(S,open('sec9.json','w'),ensure_ascii=False)
# second-pass findings M (sec8) and N (sec9/10)
for fn in ['findings_M.md','findings_N.md']:
    if os.path.exists(fn):
        for sec,fx in _res(fn).items(): apply(sec+'.json',fx)
S=json.load(open('sec10.json')); n=0
for it in S:
    if isinstance(it[1],str) and it[0]!='note':
        x=N(it[1])
        for a in [N('(אֶת־יוֹם הַשַּׁבָּת הַזֶּה וְ) אֶת יוֹם הַכִּפֻּרִים'),N('(אֶת יוֹם הַשַּׁבָּת הַזֶּה וְ) אֶת יוֹם הַכִּפֻּרִים')]:
            if a in x: x=x.replace(a,'אֶת יוֹם (לשבת: '+N('הַשַּׁבָּת הַזֶּה לִקְדֻשָּׁה וְלִמְנוּחָה וְאֶת יוֹם')+') '+N('הַכִּפֻּרִים')); n+=1
        it[1]=x
json.dump(S,open('sec10.json','w'),ensure_ascii=False); print('yk shabbos insert',n)
S=json.load(open('sec10.json')); n=0
for it in S:
    if isinstance(it[1],str) and it[0]!='note':
        c=strip_map(N(it[1]))[0].replace('־',' ').strip()
        if c in ('(את יום השבת הזה ו)','(אתיום השבת הזה ו)'):
            it[1]='(לשבת: אֶת יוֹם הַשַּׁבָּת הַזֶּה לִקְדֻשָּׁה וְלִמְנוּחָה וְ)'; n+=1
json.dump(S,open('sec10.json','w'),ensure_ascii=False); print('yk shabbos items',n)

# ---- round 28: second-pass findings P (sec8 rest), Q (sec9 rest), R (sec1-3,5,6) ----
for fn in ['findings_P.md','findings_Q.md','findings_R.md']:
    if os.path.exists(fn):
        for sec,fx in _res(fn).items():
            fx=[(a,b) for a,b in fx if 'פדיום' not in strip_map(N(b))[0]]
            apply(sec+'.json',fx)
for f in ['sec5.json','sec6.json','sec8.json','sec9.json','sec10.json']:
    S=json.load(open(f)); ch=0
    for it in S:
        if isinstance(it[1],str) and it[0]!='note':
            x=N(it[1]); y=x.replace(N('לְךָ תִכְרַע'),N('לְךָ תִּכְרַע'))
            if y!=x: it[1]=y; ch+=1
    if ch: json.dump(S,open(f,'w'),ensure_ascii=False)

# ---- round 28b: day zemiros per IY 285-287: add "ברוך אדני יום יום" (was missing), tidy "לא תחסר" ----
S=json.load(open('sec8.json'))
S=[it for it in S if not (it[0]=='small' and strip_map(N(it[1]))[0].startswith('נ"א: תחסר'))]
for it in S:
    if it[0]=='t' and it[1].startswith('מחבר:'): it[0]='note'
if not any(isinstance(x,str) and 'ישע ופדיום' in strip_map(N(x))[0] for t,x in S):
    import sys; sys.path.insert(0,'/home/claude/sef')
    from get import get
    D=list(get("Siddur Sefard, Shabbat Day Meal, Zemirot").values())[0]
    cl=lambda s: N(re.sub('<[^>]+>','',s)).replace('\u05c3',':').replace('\u0592','').strip()
    k=[i for i,(t,x) in enumerate(S) if t=='h' and x.startswith('זמירות ליום שבת')][0]
    S[k+1:k+1]=[['t',re.sub(r'\.(?=\S)','. ',cl(D[i]))] for i in range(1,13)]+[["note","* * *"]]
    print('baruch hashem yom yom added')
json.dump(S,open('sec8.json','w'),ensure_ascii=False)

# ---- round 29: from the MRK siddur's "נוסח הגר"א" notes ----
S=json.load(open('sec8.json'))
k=[i for i,(t,x) in enumerate(S) if t=='title' and x.startswith('סדר הבדלה')]
if k:
    k=k[0]; S=[it for i,it in enumerate(S) if not (k<i<k+14 and isinstance(it[1],str) and strip_map(N(it[1]))[0].replace(',','').startswith(('יהוה צבאות אשרי אדם','יהוה הושיעה המלך')))]
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
S=json.load(open('sec9.json'))
if not any(t=='note' and 'אין אומרים כלל הושענות בשבת' in x for t,x in S):
    k=[i for i,(t,x) in enumerate(S) if t=='h' and x.strip()=='לשבת']
    if k: S.insert(k[0]+1,['note','לדעת הגר"א אין אומרים כלל הושענות בשבת (ביאור הגר"א או"ח סי׳ תרס).'])
json.dump(S,open('sec9.json','w'),ensure_ascii=False)

# ---- round 30: resolve the open questions by the Gra's own sources; follow IY where no Gra source ----
def _ld(s): return json.load(open(f'sec{s}.json'))
def _sv(s,S): json.dump(S,open(f'sec{s}.json','w'),ensure_ascii=False)
def _c(x): return strip_map(N(x))[0].replace('־',' ') if isinstance(x,str) else ''
def _rep(S,old,new,types=None,maxn=99):
    n=0
    for it in S:
        if isinstance(it[1],str) and old in it[1] and (types is None or it[0] in types) and n<maxn:
            it[1]=it[1].replace(old,new); n+=1
    return n
R30={}
# -- Avos per Biur HaGra (Vilna 1836) --
S=_ld(11)
R30['kva']=_rep(S,'עֲשֵׂה תוֹרָתְךָ קֶבַע. אֱמֹר','עֲשֵׂה תוֹרָתְךָ קֶבַע, וּמְלַאכְתְּךָ עֲרַאי. אֱמֹר')
YR=' יְהִי רָצוֹן מִלְּפָנֶיךָ יְהֹוָה אֱלֹהֵינוּ וֵאלֹהֵי אֲבוֹתֵינוּ, שֶׁיִּבָּנֶה בֵּית הַמִּקְדָּשׁ בִּמְהֵרָה בְיָמֵינוּ וְתֵן חֶלְקֵנוּ בְתוֹרָתֶךָ:'
for i,it in enumerate(S):
    if isinstance(it[1],str) and 'וּבֹשֶׁת פָּנִים לְגַן עֵדֶן. יְהִי רָצוֹן' in it[1]:
        it[1]=it[1].split(' יְהִי רָצוֹן')[0].rstrip()[:-1]+':  '
        for j in range(i+1,i+6):
            if _c(S[j][1]).startswith('בן הא הא'):
                S[j][1]=S[j][1].rstrip()+YR; R30['yr']=1
OY='וְאוֹמֵר אֹרֶךְ יָמִים בִּימִינָהּ בִּשְׂמֹאולָהּ עֹשֶׁר וְכָבוֹד. '
for it in S:
    if isinstance(it[1],str) and 'וְתֹמְכֶיהָ מְאֻשָּׁר. וְאוֹמֵר כִּי לִוְיַת' in it[1] and OY in it[1]:
        it[1]=it[1].replace(OY,'').replace('וְתֹמְכֶיהָ מְאֻשָּׁר. ','וְתֹמְכֶיהָ מְאֻשָּׁר. '+OY); R30['orech']=1
R30['chochma']=_rep(S,'וְהַכָּבוֹד וְהַחָכְמָה וְהַזִּקְנָה','וְהַכָּבוֹד וְהַזִּקְנָה')
for it in S:
    if isinstance(it[1],str) and it[1].startswith('חֲמִשָּׁה קִנְיָנִים'):
        x=it[1].replace('חֲמִשָּׁה קִנְיָנִים','אַרְבָּעָה קִנְיָנִים',1).replace(' אַבְרָהָם קִנְיָן אֶחָד,','')
        a=x.index('שָׁמַיִם וָאָרֶץ מִנַּיִן, דִּכְתִיב,'); b=x.index('וַיְבָרְכֵהוּ וַיֹּאמַר')
        it[1]=x[:a]+'שָׁמַיִם וָאָרֶץ מִנַּיִן, דִּכְתִיב, '+x[b:]; R30['arba']=1
# -- bedtime Shema per Hagahos HaGra Shevuos 15b (as cited in the MRK siddur) --
for it in S[:32]:
    if it[0]=='pasuk' and it[1].startswith('יֹשֵׁב בְּסֵתֶר') and 'לֹא־תְאֻנֶּה' in it[1]:
        it[1]=it[1].split(' לֹא־תְאֻנֶּה')[0]; R30['ps91']=1
    if it[0]=='pasuk' and it[1].startswith('מִזְמוֹר לְדָוִד בְּבָרְחוֹ'):
        it[1]=it[1].split('בְּנוֹ: ',1)[1]; R30['ps3']=1
if not any(it[0]=='note' and 'שבועות טו' in it[1] for it in S[:32]):
    k=[i for i,it in enumerate(S[:32]) if it[0]=='pasuk' and it[1].startswith('יֹשֵׁב בְּסֵתֶר')]
    if k: S.insert(k[0],['note','"יושב בסתר" עד "כי אתה ה׳ מחסי", ו"ה׳ מה רבו צרי" עד "לה׳ הישועה" (שבועות טו, ב, והגהות הגר"א שם):'])
# -- mila per IY --
R30['ploni']=_rep(S,'זֶה הַקָּטָן (פלוני) גָּדוֹל יִהְיֶה','(פלוני) זֶה הַקָּטָן גָּדוֹל יִהְיֶה')
R30['tzaveh']=_rep(S,'צַוֵּה לְהַצִּיל','צַוֵּה (נ״א צִוָּה) לְהַצִּיל')
_sv(11,S)
# -- Baruch shepetarani with Shem u'malchus (Biur HaGra OC 225:2 "וכן עיקר") --
S=_ld(5)
R30['petarani']=_rep(S,'בָּרוּךְ שֶׁפְּטָרַֽנִי מֵעָנְשׁוֹ','בָּרוּךְ אַתָּה יְהֹוָה אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם שֶׁפְּטָרַֽנִי מֵעָנְשׁוֹ')
for i,it in enumerate(S):
    if it[0]=='note' and it[1].startswith('אבי הבר מצוה') and 'רכה' not in it[1]:
        it[1]=it[1].rstrip(':')+' (בשם ומלכות – ביאור הגר"א או"ח סי׳ רכה ס"ב):'
for it in S:
    if isinstance(it[1],str) and it[1].startswith('הַיּוֹם יוֹם') and 'בְּבֵית הַמִּקְדָּשׁ' in it[1]:
        it[1]=it[1].replace('בְּבֵית הַמִּקְדָּשׁ','בַּמִּקְדָּשׁ'); R30['mikdash']=R30.get('mikdash',0)+1
BN=' (וְתִיהַב לִי בְּנִין דִּכְרִין דְּעָבְדִין רְעוּתָךְ)'
for s in (5,8):
    T=S if s==5 else _ld(8)
    for it in T:
        if isinstance(it[1],str) and 'דְּתִפְתַּח לִבָּאי בְּאוֹרַיְתָֽא וְתַשְׁלִים' in it[1]:
            it[1]=it[1].replace('בְּאוֹרַיְתָֽא וְתַשְׁלִים','בְּאוֹרַיְתָֽא'+BN+' וְתַשְׁלִים'); R30['banin']=R30.get('banin',0)+1
    if s==8: _sv(8,T)
_sv(5,S)
# -- benching --
S=_ld(7)
R30['bone']=_rep(S,'בּוֹנֵה בְרַחֲמָיו יְרוּשָׁלָ','בּוֹנֵה יְרוּשָׁלָ')
for it in S:
    if it[0]=='t' and it[1].strip()=='רַבּוֹתַי נְבָרֵךְ:': it[1]='הַב לָן וּנְבָרֵךְ:'; R30['hav']=1
n0=len(S); S=[it for it in S if not (isinstance(it[1],str) and it[1].startswith('יְהִי רָצוֹן שֶׁלֹּא יֵבוֹשׁ'))]; R30['yevosh']=n0-len(S)
_sv(7,S)
# -- Shabbos --
S=_ld(8)
for it in S:
    if it[0]=='note' and it[1].startswith('בשבת, ובשבת חול המועד פסח אומרים'):
        it[1]='בשבת, ובשבת חול המועד – אף של סוכות (מעשה רב סי׳ רכו) – אומרים:'; R30['haft']=1
    if it[0]=='note' and it[1].startswith('בשלוש רגלים ובשבת חוה"מ סוכות'): it[1]='בשלוש רגלים אומרים:'
    if it[0]=='t' and it[1].strip()=='חַג הַמַּצּוֹת': it[1]='חַג הַמַּצּוֹת הַזֶּה'; R30['matzos']=1
    if it[0]=='t' and it[1].startswith('אֶחָד אֱלֹהֵינוּ. גָּדוֹל'): it[1]=it[1].replace('אֶחָד אֱלֹהֵינוּ','אֶחָד (הוּא) אֱלֹהֵינוּ'); R30['hu']=1
    if isinstance(it[1],str) and 'כִּי אֵל מֶלֶךְ נֶאֱמָן וְרַחֲמָן אָתָּה: בָּרוּךְ אַתָּה יְהֹוָה. הָאֵל הַנֶּאֱמָן' in it[1]:
        it[1]=it[1].replace('נֶאֱמָן וְרַחֲמָן אָתָּה: בָּרוּךְ','נֶאֱמָן (וְרַחֲמָן) אָתָּה: בָּרוּךְ'); R30['rachaman']=1
    if isinstance(it[1],str) and 'עַתִּיק יוֹמִין, לְמִנְחָה, עֲדֵי' in it[1]: it[1]=it[1].replace('לְמִנְחָה, עֲדֵי','לְמִנְחָה (לְמִצְחָא), עֲדֵי'); R30['mitzcha']=1
for i,it in enumerate(S):
    if it[0]=='t' and it[1].startswith('עַל יִשְׂרָאֵל וְעַל רַבָּנָן'):
        for j in (i+1,i+2):
            S[j][1]=N(S[j][1]).replace('וְחַיִּים עָלֵ','וְחַיִּים טוֹבִים עָלֵ').replace('הוּא יַעֲשֶׂה שָׁלוֹם','הוּא יַעֲשֶׂה בְרַחֲמָיו שָׁלוֹם')
        R30['kdr']=R30.get('kdr',0)+1
_sv(8,S)
# -- Vatodi'enu (Hagahos HaGra Berachos 33b, as cited in the MRK siddur) --
VN='בנוסח "ותודיענו" נמחקו התיבות "ותנחילנו זמני ששון ומועדי קדש וחגי נדבה" על פי הגהות הגר"א (ברכות לג, ב).'
for s in (9,10):
    S=_ld(s); out=[]
    for it in S:
        if isinstance(it[1],str) and it[1].startswith('וַתּוֹדִיעֵ') and 'וְחַגֵּי נְדָבָה. ' in it[1]:
            a=it[1].index('וַתַּנְחִילֵ'); b=it[1].index('וְחַגֵּי נְדָבָה. ')+len('וְחַגֵּי נְדָבָה. ')
            it[1]=it[1][:a]+it[1][b:]; R30['vatodi']=R30.get('vatodi',0)+1
            out.append(it); out.append(['note',VN]); continue
        out.append(it)
    S=out
    # -- Shabbos hoshana: IY adds "אני והו הושיעה נא" after the last "כהושעת" --
    if s==9:
        for it in S:
            if isinstance(it[1],str) and 'רוֹנְנִים אֲנִי וָהוֹ הוֹשִׁיעָה נָּא. כֵּן הוֹשַׁע נָא' in it[1] and not it[1].rstrip().endswith('אֲנִי וָהוֹ הוֹשִׁיעָה נָּא:'):
                it[1]=it[1].rstrip()+' אֲנִי וָהוֹ הוֹשִׁיעָה נָּא:'; R30['vaho']=1
    _sv(s,S)
# -- Elokai netzor on Shabbos / Yom Tov: note --
EN='לדעת הגר"א אין אומרים "אלהי נצור" בשבת ויום טוב (אמרי נועם ברכות; הנהגות הגר"א):'
for s in (8,9,10):
    S=_ld(s); out=[]; lim=10**9
    if s==10: lim=[i for i,it in enumerate(S) if it[0]=='title' and it[1].startswith('יום הכפורים')][0]
    for i,it in enumerate(S):
        if i<lim and it[0]=='t' and isinstance(it[1],str) and it[1].startswith('אֱלֹהַי נְצוֹר') and not (out and out[-1][0]=='note' and 'אמרי נועם' in out[-1][1]):
            out.append(['note',EN]); R30['en']=R30.get('en',0)+1
        out.append(it)
    _sv(s,out)
print('round30',R30)

# ---- round 32: Azor Eliyahu is the BASE (user, 19 Dec): move every recorded IY/AE difference to AE's reading ----
MT='\u05bd'
def _rx(old):
    o=N(old); out=''
    for ch in o:
        if ch==' ': out+='[ \u05be]'
        else: out+=re.escape(ch)+MT+'?'
    return re.compile(out)
R32={}
def _s(S,key,old,new,cond=None,maxper=0):
    rx=_rx(old); n=0
    for it in S:
        if isinstance(it[1],str) and (cond is None or cond(it)):
            y,k=rx.subn(N(new),it[1],count=maxper)
            if k: it[1]=y; n+=k
    R32[key]=R32.get(key,0)+n
for s in range(1,12):
    S=json.load(open(f'sec{s}.json'))
    _s(S,'av','הָאֵל הָאָב הָרַחֲמָן','הָאֵל אָב הָרַחֲמָן')
    _s(S,'divra','דִּי בְרָא כִּרְעוּתֵהּ','דִּבְרָא כִּרְעוּתֵהּ')
    _s(S,'rena','רְאֵה בְעָנְיֵנוּ','רְאֵה נָא בְעָנְיֵנוּ')
    _s(S,'yovdu','כְּרֶגַע תֹּאבֵד','כְּרֶגַע יֹאבֵדוּ')
    _s(S,'tachniem','וּתְמַגֵּר וְתַכְנִיעַ','וּתְמַגֵּר וְתַכְנִיעֵם')
    _s(S,'yad','הַיָּד הַשְּׁלוּחָה','הַיָּד שֶׁנִּשְׁתַּלְּחָה')
    _s(S,'pores','הַפּוֹרֵשׂ סֻכַּת','פּוֹרֵס סֻכַּת')
    _s(S,'hair','וְנִבְנְתָה עִיר','וְנִבְנְתָה הָעִיר')
    _s(S,'savri','סַבְרִי מָרָנָן וְרַבָּנָן וְרַבּוֹתַי','סַבְרִי רַבּוֹתַי')
    _s(S,'savri','"סברי מרנן"','"סברי רבותי"')
    _s(S,'tikva','וְתִקְוָה טוֹבָה לְדוֹרְשֶׁיךָ','וְתִקְוָה לְדוֹרְשֶׁיךָ')
    _s(S,'avos','אֲנַחְנוּ וַאֲבוֹתֵינוּ חָטָאנוּ','אֲנַחְנוּ חָטָאנוּ')
    _s(S,'ana','[אָנָּא] ','')
    _s(S,'ashma','וּמַעֲבִיר אַשְׁמוֹתֵינוּ','וּמַעֲבִיר אַשְׁמָתֵנוּ')
    _s(S,'aseret','(בעשי"ת הַשָּׁלוֹם) ','')
    _s(S,'chasima','[עוֹשֶׂה הַשָּׁלוֹם] ','')
    _s(S,'kmo','בְּהַר מוֹר כְּמוֹ שִׁוְּעָךְ','בְּהַר מוֹר שִׁוְּעָךְ')
    _s(S,'peula','פְּעוּלָתֶךָ וְרַעְיָתֶךָ','פְּעֻלָּתֶךָ וְרַעְיָתֶךָ')
    _s(S,'zeom','זְעוֹם לְנַעֵר','זְעֹם לְנַעֵר')
    _s(S,'even','תְּאַדְּרֵנוּ בְּיֶשַׁע וְגִילָה','תְּאַדְּרֵנוּ בְּאֶבֶן תְּלוּלָה')
    if s==10:
        _s(S,'gabei','עַל גַּב הַמִּזְבֵּחַ','עַל גַּבֵּי הַמִּזְבֵּחַ')
        _s(S,'osehashalom','עֹשֶׂה הַשָּׁלוֹם בִּמְרוֹמָיו','עֹשֶׂה שָׁלוֹם בִּמְרוֹמָיו')
        _s(S,'osehashalom','עוֹשֶׂה הַשָּׁלוֹם בִּמְרוֹמָיו','עוֹשֶׂה שָׁלוֹם בִּמְרוֹמָיו')
        _s(S,'retze','(אֱלֹהֵינוּ וֵאלֹהֵי אֲבוֹתֵינוּ רְצֵה בִמְנוּחָתֵנוּ) ','')
        for a,b in [('וַאֲנִי אֶכָּנֵס וְאֵלֵךְ','וַאֲנִי אֵלֵךְ'),('וַאֲנַחְנוּ נִכָּנֵס וְנֵלֵךְ','וַאֲנַחְנוּ נֵלֵךְ'),('וְאַתָּה תִּכָּנֵס וְתֵלֵךְ','וְאַתָּה תֵּלֵךְ'),('וְאַתֶּם תִּכָּנְסוּ וְתֵלְכוּ','וְאַתֶּם תֵּלְכוּ'),('וְאַתְּ תִּכָּנְסִי וְתֵלְכִי','וְאַתְּ תֵּלְכִי'),('לְחַיִּים טוֹבִים אֲרוּכִים וּלְשָׁלוֹם','לְחַיִּים טוֹבִים וּלְשָׁלוֹם')]:
            _s(S,'kaparos',a,b)
        for it in S:
            if isinstance(it[1],str):
                x=it[1]
                a=_rx('שֶׁתִּסְלַח לָנוּ עַל כָּל חַטֹּאתֵינוּ'); b=_rx('וְתִמְחָל לָנוּ עַל כָּל עֲוֹנוֹתֵינוּ'); c=_rx('וּתְכַפֶּר לָנוּ עַל כָּל פְּשָׁעֵינוּ')
                if a.search(x) and b.search(x) and c.search(x):
                    x=a.sub(N('שֶׁתְּכַפֶּר לָנוּ עַל כָּל חַטֹּאתֵינוּ'),x); x=b.sub(N('וְתִסְלַח לָנוּ עַל כָּל עֲוֹנוֹתֵינוּ'),x); x=c.sub(N('וְתִמְחָל לָנוּ עַל כָּל פְּשָׁעֵינוּ'),x)
                    it[1]=x; R32['uvchen']=R32.get('uvchen',0)+1
        _s(S,'aseh','עַל מִצְוַת עֲשֵׂה וְעַל מִצְוַת לֹא תַעֲשֶׂה','עַל עֲשֵׂה וְעַל לֹא תַעֲשֶׂה')
        _s(S,'sheg','אֶת הַגְּלוּיִים לָנוּ וְאֶת שֶׁאֵינָם','אֶת שֶׁגְּלוּיִים לָנוּ וְאֶת שֶׁאֵינָם')
        _s(S,'dor','יְשֻׁרוּן בְּכָל דּוֹר וָדוֹר וּמִבַּלְעָדֶיךָ','יְשֻׁרוּן וּמִבַּלְעָדֶיךָ')
        _s(S,'ela','מוֹחֵל וְסוֹלֵחַ (אֶלָּא אָתָּה)','מוֹחֵל וְסוֹלֵחַ')
        _s(S,'ela','מוֹחֵל וְסוֹלֵחַ אֶלָּא אָתָּה','מוֹחֵל וְסוֹלֵחַ')
    n0=len(S)
    if s==1:
        S=[it for it in S if not (isinstance(it[1],list) and it[1] and _c(it[1][0]).lstrip().startswith('יגדל אלהים חי'))]
    if s==2:
        out=[]
        for i,it in enumerate(S):
            c0=_c(it[1]) if isinstance(it[1],str) else ''
            nx=_c(S[i+1][1]) if i+1<len(S) and isinstance(S[i+1][1],str) else ''
            if c0.startswith(('ברכי נפשי אתיהוה יהוה אלהי','[לשם יחוד','מהיקר חסדך','[ומחכמתך','[וארשתיך')): continue
            if it[0]=='note' and nx.startswith(('ברכי נפשי אתיהוה יהוה אלהי','[לשם יחוד','מהיקר חסדך')): continue
            out.append(it)
        S=out
    if s==8:
        S=[it for it in S if not (isinstance(it[1],str) and _c(it[1]).startswith('קוה אל יהוה. חזק'))]
    R32['removed']=R32.get('removed',0)+n0-len(S)
    json.dump(S,open(f'sec{s}.json','w'),ensure_ascii=False)
print('round32',R32)

# ---- round 33: Azor Eliyahu is the base — apply page-by-page findings (ae/part_*.md) + structural edits (ae/struct.py) ----
import sys as _sys, glob as _glob
_sys.path.insert(0,'/home/claude/siddur/ae')
import apply as _aeapply, struct as _aestruct
_ok,_bad,_log=_aeapply.run(sorted(_glob.glob('/home/claude/siddur/ae/part_*.md')),filt=True)
print('round33 text',_ok,'applied,',_bad,'not applied')
open('/home/claude/siddur/ae/notapplied.txt','w').write('\n'.join(_log))
for _p in ('part_A','part_A2','part_B','part_C','part_D','part_E','part_F','part_avos_gra','part_D3','part_E','part_E2','part_F2','part_F3','part_F4'):
    if hasattr(_aestruct,_p): getattr(_aestruct,_p)()
print('round33 struct', _aestruct.LOG)

import runpy as _rp
_rp.run_path('/home/claude/siddur/ae/fuzzy.py')
