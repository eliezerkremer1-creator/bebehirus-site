import re
src=open('/home/claude/sp/vayishlach/print/print2.py',encoding='utf8').read()
ns={}
for l in src.split('\n'):
    if re.match(r'^(FD|FA|FS)=',l): exec(l,ns)
FD,FA,FS=ns['FD'],ns['FA'],ns['FS']
css='''
@font-face{font-family:FR;font-weight:400;src:url(file://FRH4),url(file://FRL4)}
@font-face{font-family:FR;font-weight:700;src:url(file://FRH7),url(file://FRL7)}
@font-face{font-family:AS;font-weight:400;src:url(file://ASH4),url(file://ASL4)}
@font-face{font-family:AS;font-weight:700;src:url(file://ASH7),url(file://ASL7)}
@font-face{font-family:SZ;src:url(file://SUEZ)}
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;direction:rtl;font-family:FR,serif;color:#111}
.pg{width:210mm;height:297mm;padding:17mm 17mm 14mm;page-break-after:always;position:relative}
.top{font-family:AS;font-size:9.5pt;color:#1f2a44;display:flex;justify-content:space-between;border-bottom:.6pt solid #9a7b2f;padding-bottom:1.5mm}
h1{font-family:SZ;font-weight:400;color:#1f2a44;font-size:25pt;text-align:center;margin:6mm 0 0}
.sub{font-family:AS;text-align:center;color:#9a7b2f;font-size:11.5pt;margin-bottom:5mm}
h2{font-family:SZ;font-weight:400;font-size:15pt;color:#1f2a44;margin:6mm 0 1mm;border-bottom:1pt solid #9a7b2f;padding-bottom:.8mm}
h2 small{font-family:AS;font-size:10pt;color:#555;font-weight:400;margin-right:2mm}
p.x{font-family:AS;font-size:10.3pt;line-height:1.45;margin:1mm 0 2.5mm;color:#222}
table{border-collapse:collapse;width:100%;margin-top:1.5mm}
th{font-family:AS;font-weight:700;font-size:10pt;background:#1f2a44;color:#fff;padding:1.6mm 2mm;text-align:right}
td{font-size:12pt;padding:1.8mm 2mm;border:.5pt solid #b9b3a3;vertical-align:top;line-height:1.35}
td small,.n{font-family:AS;font-size:9.3pt;color:#444;display:block;line-height:1.35;margin-top:.5mm}
td.no{color:#888;font-family:AS;font-size:10pt}
tr.hl td{background:#f6f1e3}
.root{margin:3mm auto 0;width:44mm;text-align:center;background:#1f2a44;color:#fff;font-family:SZ;font-size:16pt;padding:1.5mm;border-radius:1.5mm}
.stem{width:0;height:5mm;border-right:1pt solid #1f2a44;margin:0 auto}
.bar{height:0;border-top:1pt solid #1f2a44;margin:0 auto}
.cols{display:flex;gap:3mm;align-items:flex-start}
.col{flex:1;text-align:center}
.col .stem{height:4mm}
.bx{border:.8pt solid #1f2a44;border-radius:1.5mm;padding:1.2mm 1mm;font-size:12.5pt;background:#fff;line-height:1.3}
.bx.w{background:#f6f1e3;border-color:#9a7b2f}
.bx.s{background:#e9edf5;font-weight:700}
.bx.g{font-size:11.5pt;border-style:solid;border-color:#8a93a8}
.bx small{font-family:AS;font-size:8.8pt;color:#444;display:block;font-weight:400}
.gl{display:flex;flex-wrap:wrap;gap:1mm;justify-content:center}
.gl .bx{min-width:15mm}
.seven .col{flex:1}
.seven .bx{font-size:11.2pt;padding:1mm .5mm}
.seven .bx.g{font-size:10.6pt;margin-top:1mm}
.tl{display:flex;gap:0;margin-top:2mm}
.tl div{flex:1;border:.8pt solid #1f2a44;padding:2mm 2mm;font-size:11pt;line-height:1.35;position:relative;background:#fff}
.tl div+div{border-right:none}
.tl b{font-family:SZ;font-weight:400;color:#1f2a44;font-size:12.5pt;display:block}
.tl i{font-style:normal;font-family:AS;font-size:9pt;color:#9a7b2f;display:block}
.tl span{font-family:AS;font-size:9.4pt;color:#333;display:block;margin:.6mm 0 1mm}
table.k td{padding:1mm 2mm;font-size:11.3pt}
.p2 h2{margin-top:4.5mm}
.ft{position:absolute;bottom:8mm;left:0;right:0;text-align:center;font-family:AS;font-size:9pt;color:#555}
'''
for k,v in {'FRH4':FD%('hebrew','400'),'FRL4':FD%('latin','400'),'FRH7':FD%('hebrew','700'),'FRL7':FD%('latin','700'),'ASH4':FA%('hebrew','400'),'ASL4':FA%('latin','400'),'ASH7':FA%('hebrew','700'),'ASL7':FA%('latin','700'),'SUEZ':FS}.items(): css=css.replace(k,v)
top='<div class="top"><span>תורה בבהירות · פרשת וישלח</span><span>פרק לו · תולדות עשו</span></div>'
def gl(names,cls='g'): return '<div class="gl">'+''.join(f'<div class="bx {cls}">{n}</div>' for n in names)+'</div>'
P1=top+'''<h1>תולדות עשו</h1><div class="sub">פרק לו במבט אחד</div>
<h2>א. נשי עשו <small>פסוקים ב–ה</small></h2>
<p class="x">בפרשת תולדות נזכרו שלוש נשים, וכאן נזכרו שלוש נשים, אבל רק שתיים מהן הן אותן נשים. בשתיים נשאר שם האב ונתחלף רק שם הבת. השלישית שבתולדות, יהודית, מתה בלא בנים ולא נזכרה כאן; ואהליבמה היא אישה אחרת (רשב״ם).</p>
<table>
<tr><th style="width:27%">בפרשת תולדות</th><th style="width:31%">בפרשתנו</th><th style="width:14%">מוצאה</th><th>בניה</th></tr>
<tr><td>יְהוּדִית בַּת בְּאֵרִי הַחִתִּי<small>כו, לד</small></td><td class="no">לא נזכרה</td><td>מבנות כנען</td><td class="no">מתה בלא בנים</td></tr>
<tr class="hl"><td>בָּשְׂמַת בַּת אֵילֹן הַחִתִּי<small>כו, לד</small></td><td>עָדָה בַּת אֵילוֹן הַחִתִּי<small>היא בשמת; שני שמות היו לה</small></td><td>מבנות כנען</td><td>אֱלִיפָז</td></tr>
<tr><td>מָחֲלַת בַּת יִשְׁמָעֵאל<small>כח, ט</small></td><td>בָּשְׂמַת בַּת יִשְׁמָעֵאל<small>היא מחלת</small></td><td>בת ישמעאל</td><td>רְעוּאֵל</td></tr>
<tr class="hl"><td class="no">לא נזכרה</td><td>אָהֳלִיבָמָה בַּת עֲנָה בַּת צִבְעוֹן הַחִוִּי<small>האחרונה שנשא עשו</small></td><td>מבנות כנען</td><td>יְעוּשׁ, יַעְלָם, קֹרַח</td></tr>
</table>
<p class="x" style="margin-top:2.5mm"><b>סדר הנשים:</b> בפסוק ב נמנו תחילה שתי הנשים שמבנות כנען (עדה ואהליבמה), ואחר כך בת ישמעאל. בפסוקים ד–ה, בלידת הבנים, נמנתה אהליבמה אחרונה, מפני שהיא האחרונה שנשא.</p>
<h2>ב. בני עשו ובני בניו <small>פסוקים ד–יח</small></h2>
<div class="root">עֵשָׂו</div><div class="stem"></div><div class="bar" style="width:67%"></div>
<div class="cols">
 <div class="col"><div class="stem"></div><div class="bx w">עָדָה<small>בת אילון החתי</small></div><div class="stem"></div><div class="bx s">אֱלִיפָז<small>בכור עשו</small></div><div class="stem"></div>'''+gl(['תֵּימָן','אוֹמָר','צְפוֹ','גַּעְתָּם','קְנַז'])+'''<div class="stem"></div><div class="bx g" style="border-style:dashed">עֲמָלֵק<small>מתמנע, פילגש אליפז</small></div></div>
 <div class="col"><div class="stem"></div><div class="bx w">בָּשְׂמַת<small>בת ישמעאל</small></div><div class="stem"></div><div class="bx s">רְעוּאֵל</div><div class="stem"></div>'''+gl(['נַחַת','זֶרַח','שַׁמָּה','מִזָּה'])+'''</div>
 <div class="col"><div class="stem"></div><div class="bx w">אָהֳלִיבָמָה<small>בת ענה בת צבעון החוי</small></div><div class="stem"></div>'''+gl(['יְעוּשׁ','יַעְלָם','קֹרַח'],'s')+'''</div>
</div>
<p class="x" style="margin-top:4mm"><b>אלופי בני עשו</b> (פסוקים טו–יח) הם בני בניו של עשו שבטבלה הזאת: בני אליפז ובני רעואל, ושלושת בני אהליבמה. בין אלופי אליפז נמנה גם "אלוף קֹרַח"; אין זה קרח בן אהליבמה, אלא אחד מבני בניו של אליפז.</p>
<div class="ft">- א -</div>'''
def col(head,sub,kids,extra=''):
    return f'<div class="col"><div class="bx s">{head}'+(f'<small>{sub}</small>' if sub else '')+'</div><div class="stem"></div>'+''.join(f'<div class="bx g">{k}</div>' for k in kids)+extra+'</div>'
P2=top+'''<h2 style="margin-top:5mm">ג. בני שעיר החורי <small>פסוקים כ–ל</small></h2>
<p class="x">שעיר היה מאומת החורי, ובניו ישבו בארץ שעיר קודם שבא עשו לשם. שבעת בניו הם "אלופי החורי". שתי נשים מן המשפחה הזאת נכנסו לבית עשו, והן מסומנות בקו מקווקו.</p>
<div class="root" style="width:60mm">שֵׂעִיר הַחֹרִי</div><div class="stem"></div><div class="bar" style="width:86%"></div>
<div class="cols seven">'''+\
col('לוֹטָן','',['חֹרִי','הֵימָם'],'<div class="bx g" style="border-style:dashed;background:#f6f1e3">תִּמְנַע<small>אחות לוטן; פילגש אליפז, אם עמלק</small></div>')+\
col('שׁוֹבָל','',['עַלְוָן','מָנַחַת','עֵיבָל','שְׁפוֹ','אוֹנָם'])+\
col('צִבְעוֹן','',['וְאַיָּה','עֲנָה<small>שמצא את הימים</small>'],'<div class="stem" style="height:3mm"></div><div class="bx g" style="border-style:dashed;background:#f6f1e3">אָהֳלִיבָמָה<small>בת ענה בן צבעון; אשת עשו</small></div>')+\
col('עֲנָה','בן שעיר',['דִּשֹׁן','אָהֳלִיבָמָה<small>אחרת, ואינה אשת עשו</small>'])+\
col('דִּשׁוֹן','',['חֶמְדָּן','אֶשְׁבָּן','יִתְרָן','כְּרָן'])+\
col('אֵצֶר','',['בִּלְהָן','זַעֲוָן','עֲקָן'])+\
col('דִּישָׁן','',['עוּץ','אֲרָן'])+'''</div>
<p class="x" style="margin-top:3mm"><b>שני "ענה" ושתי "אהליבמה":</b> ענה בן צבעון הוא אבי אהליבמה אשת עשו, ולכן נקראת "בת ענה בת צבעון". ענה בן שעיר הוא אחי צבעון, וגם לו בת ששמה אהליבמה (פסוק כה).</p>
<h2>ד. סדר השלטון בארץ שעיר <small>שלוש רשימות האלופים והמלכים</small></h2>
<div class="tl">
<div><i>פסוקים כ–ל</i><b>1. אלופי החורי</b><span>ראשי המשפחות של החורי, שמשלו בארץ שעיר קודם שירשוה בני עשו.</span>לוטן, שובל, צבעון, ענה, דישון, אצר, דישן</div>
<div><i>פסוקים טו–יח</i><b>2. אלופי בני עשו</b><span>ראשי המשפחות של בני עשו בדור הראשון, והם בני בניו של עשו.</span>לאליפז שבעה, לרעואל ארבעה, לאהליבמה שלושה</div>
<div><i>פסוקים לא–לט</i><b>3. מלכי אדום</b><span>אחר שגברו בני עשו על החורי, מלכו עליהם שמונה מלכים, זה אחר זה, כל אחד ממקום אחר.</span></div>
<div><i>פסוקים מ–מג</i><b>4. אלופי עשו</b><span>האלופים שעמדו לאדום אחר שפסקה המלכות, כל אחד על מקום אחד.</span>תמנע, עלוה, יתת, אהליבמה, אלה, פינון, קנז, תימן, מבצר, מגדיאל, עירם</div>
</div>
<h2>ה. מלכי אדום <small>פסוקים לא–לט</small></h2>
<table class="k">
<tr><th style="width:5%"></th><th style="width:30%">המלך</th><th style="width:30%">מקומו</th><th>מה שפירש בו הכתוב</th></tr>
<tr><td>א</td><td>בֶּלַע בֶּן בְּעוֹר</td><td>דִּנְהָבָה</td><td class="no"></td></tr>
<tr class="hl"><td>ב</td><td>יוֹבָב בֶּן זֶרַח</td><td>בָּצְרָה</td><td class="no"></td></tr>
<tr><td>ג</td><td>חֻשָׁם</td><td>ארץ התימני <span class="n" style="display:inline">(ארץ הדרום)</span></td><td class="no"></td></tr>
<tr class="hl"><td>ד</td><td>הֲדַד בֶּן בְּדַד</td><td>עֲוִית</td><td>הכה את מדין בשדה מואב</td></tr>
<tr><td>ה</td><td>שַׂמְלָה</td><td>מַשְׂרֵקָה</td><td class="no"></td></tr>
<tr class="hl"><td>ו</td><td>שָׁאוּל</td><td>רְחֹבוֹת הַנָּהָר <span class="n" style="display:inline">(שעל נהר פרת)</span></td><td class="no"></td></tr>
<tr><td>ז</td><td>בַּעַל חָנָן בֶּן עַכְבּוֹר</td><td class="no">לא נזכר</td><td class="no"></td></tr>
<tr class="hl"><td>ח</td><td>הֲדַר</td><td>פָּעוּ</td><td>אשתו מְהֵיטַבְאֵל בַּת מַטְרֵד בַּת מֵי זָהָב</td></tr>
</table>
<div class="ft">- ב -</div>'''
html=f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body><div class="pg">{P1}</div><div class="pg p2">{P2}</div></body></html>'
open('c.html','w',encoding='utf8').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sp/vayishlach/chart/c.html');pg.wait_for_timeout(800)
    print(pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>[p.scrollHeight,p.clientHeight,Math.max(...[...p.children].filter(c=>!c.classList.contains('ft')).map(c=>Math.round(c.getBoundingClientRect().bottom-p.getBoundingClientRect().top)))])"))
    pg.pdf(path='פרק לו - תולדות עשו - טבלה.pdf',prefer_css_page_size=True,print_background=True)
    b.close()
