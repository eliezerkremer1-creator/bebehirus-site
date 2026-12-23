# Round 3: fixes by Maaseh Rav re-read
import json,re,unicodedata as u
from cfix import apply
N=lambda s:u.normalize('NFD',s)
MK='[֑-ׇ]'; st=lambda x:re.sub(MK,'',x) if isinstance(x,str) else ''
ALHAKOL=N('עַל הַכֹּל יִתְגַּדַּל וְיִתְקַדַּשׁ וְיִשְׁתַּבַּח וְיִתְפָּאַר וְיִתְרוֹמַם וְיִתְנַשֵּׂא שְׁמוֹ שֶׁל מֶלֶךְ מַלְכֵי הַמְּלָכִים הַקָּדוֹשׁ בָּרוּךְ הוּא, בָּעוֹלָמוֹת שֶׁבָּרָא, הָעוֹלָם הַזֶּה וְהָעוֹלָם הַבָּא, כִּרְצוֹנוֹ וְכִרְצוֹן יְרֵאָיו וְכִרְצוֹן כָּל בֵּית יִשְׂרָאֵל. צוּר הָעוֹלָמִים, אֲדוֹן כָּל הַבְּרִיּוֹת, אֱלוֹהַּ כָּל הַנְּפָשׁוֹת, הַיּוֹשֵׁב בְּמֶרְחֲבֵי מָרוֹם, הַשּׁוֹכֵן בִּשְׁמֵי שְׁמֵי קֶדֶם. קְדֻשָּׁתוֹ עַל הַחַיּוֹת, וּקְדֻשָּׁתוֹ עַל כִּסֵּא הַכָּבוֹד. וּבְכֵן יִתְקַדַּשׁ שִׁמְךָ יְהֹוָה אֱלֹהֵינוּ בָּנוּ לְעֵינֵי כָּל חָי, וְנֹאמַר לְפָנָיו שִׁיר חָדָשׁ כַּכָּתוּב: שִׁירוּ לֵאלֹהִים זַמְּרוּ שְׁמוֹ סֹלּוּ לָרֹכֵב בָּעֲרָבוֹת בְּיָהּ שְׁמוֹ וְעִלְזוּ לְפָנָיו. וְנִרְאֵהוּ עַיִן בְּעַיִן בְּשׁוּבוֹ אֶל נָוֵהוּ כַּכָּתוּב: כִּי עַיִן בְּעַיִן יִרְאוּ בְּשׁוּב יְהֹוָה צִיּוֹן. וְנֶאֱמַר: וְנִגְלָה כְּבוֹד יְהֹוָה וְרָאוּ כָל בָּשָׂר יַחְדָּו כִּי פִּי יְהֹוָה דִּבֵּר:')
s5=json.load(open('sec5.json'))
def grab(start):
    i=next(k for k,(t,x) in enumerate(s5) if st(x).startswith('יתגדל') and any('תתקבל' in st(s5[k+j][1]) for j in range(1,4))) if start=='shalem' else next(k for k,(t,x) in enumerate(s5) if st(x).startswith('יתגדל'))
    out=[s5[i]]; k=i+1
    while k<len(s5) and s5[k][0]=='t' and re.match('(יהא שמה|תתקבל|יהא שלמא|עושה שלום)',st(s5[k][1])):
        if start=='half' and not st(s5[k][1]).startswith('יהא שמה'): break
        out.append(s5[k]); k+=1
    return out
SH=grab('shalem'); HF=grab('half')
for fn in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(fn)); out=[]
    for t,x in S:
        y=st(x)
        if fn=='sec10.json' and t=='t' and y.startswith('יתגדל') and 'ויתהלל' in y:
            out+= SH if 'תתקבל' in y else HF; continue
        if isinstance(x,str) and 'וּנְטָלַתְנִי' in u.normalize('NFC',x):
            x=N(u.normalize('NFC',x).replace('שְׁכִינְתֵּהּ','שְׁכִינְתֵהּ').replace('גְּבוּרְתֵּהּ','גְּבוּרְתֵהּ'))
        out.append([t,x])
        if fn in('sec8.json',) and t=='t' and y.startswith('לך יהוה הגדלה') and 'רוממו' in y:
            out.append(['note','נוסח "על הכל" – "ובכן יתקדש שמך ה׳ אלהינו בנו לעיני כל חי" (מעשה רב סי׳ קכח; אישי ישראל עמ׳ 259):'])
            out.append(['t',ALHAKOL])
        if fn=='sec8.json' and t=='t' and y.rstrip(' :').endswith('ברוך שנתן תורה לעמו ישראל בקדשתו') and 'הכהן' in y:
            out.append(['note','קהל:']); out.append(['t',N('וְאַתֶּם הַדְּבֵקִים בַּיהֹוָה אֱלֹהֵיכֶם חַיִּים כֻּלְּכֶם הַיּוֹם:')])
    json.dump(out,open(fn,'w'),ensure_ascii=False)
    apply(fn,[x for x in [
      ('צלותהון ובעותהון דכל בית ישראל','צְלוֹתְהוֹן וּבָעוּתְהוֹן דְּכָל יִשְׂרָאֵל'),
      ('מאלף אלפי אלפים','מֵאֶלֶף אֶלֶף אַלְפֵי אֲלָפִים') if fn=='sec8.json' else None,
      ('שהכל נהיה בדברו','שֶׁהַכֹּל נִהְיֶה בִּדְבָרוֹ') if fn=='sec7.json' else None,
      ('זכרון לכלם יהיו ותשועת נפשם','זִכָּרוֹן לְכֻלָּם הָיוּ. תְּשׁוּעַת נַפְשָׁם') if fn=='sec9.json' else None,
    ] if x])
# misc nikud repairs on all sections (prayer text only)
REP=[('אֱלהֵינוּ','אֱלֹהֵינוּ'),('לַשּׂבַע','לַשֹּׂבַע'),('לַשֹׂבַע','לַשֹּׂבַע')]
for fn in ['sec%d.json'%i for i in range(1,12)]:
    S=json.load(open(fn)); out=[]
    for t,x in S:
        if isinstance(x,str) and t in('t','small','pasuk','big'):
            x=N(x)
            for a,b in REP: x=x.replace(N(a),N(b))
            x=re.sub('לַשׂ?ּ?ׂ?בַע','לַשֹּׂבַע',x) if 'לְחַיִּים' not in x or True else x
        out.append([t,x])
    json.dump(out,open(fn,'w'),ensure_ascii=False)
