import re,sys
sys.path.insert(0,'/home/claude/sp'); import tn
def gl(names,cls='g'): return '<div class="gl">'+''.join(f'<div class="bx {cls}">{n}</div>' for n in names)+'</div>'
def col(head,sub,kids,extra=''):
    return f'<div class="col"><div class="bx s">{head}'+(f'<small>{sub}</small>' if sub else '')+'</div>'+''.join(f'<div class="bx g">{k}</div>' for k in kids)+extra+'</div>'
CSS='''<style>
.c36{font-family:var(--f-ui);font-size:15px;line-height:1.6}
.c36 h3{font-family:var(--f-text);font-size:21px;color:var(--accent);margin:26px 0 4px}
.c36 h3 small{font-family:var(--f-ui);font-size:13px;color:var(--muted);font-weight:400;margin-right:8px}
.c36 p{margin:4px 0 10px}
.c36 .tw{overflow-x:auto}
.c36 table{border-collapse:collapse;width:100%;min-width:560px;margin:6px 0}
.c36 th{background:var(--accent);color:var(--paper);font-size:13.5px;padding:6px 8px;text-align:right}
.c36 td{font-family:var(--f-text);font-size:17px;padding:7px 8px;border:1px solid var(--line);vertical-align:top;background:var(--paper)}
.c36 td small{font-family:var(--f-ui);font-size:12.5px;color:var(--muted);display:block}
.c36 td.no{font-family:var(--f-ui);font-size:14px;color:var(--muted)}
.c36 .root{margin:10px auto 12px;max-width:220px;text-align:center;background:var(--accent);color:var(--paper);font-family:var(--f-text);font-weight:700;font-size:21px;padding:5px;border-radius:6px}
.c36 .cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;align-items:start}
.c36 .cols.seven{grid-template-columns:repeat(auto-fit,minmax(104px,1fr))}
.c36 .col{display:grid;gap:6px;text-align:center}
.c36 .bx{border:1px solid var(--line);border-radius:6px;padding:4px 4px;font-family:var(--f-text);font-size:17px;background:var(--paper);line-height:1.35}
.c36 .bx.w{background:var(--chip);border-color:var(--accent)}
.c36 .bx.s{background:var(--chip);font-weight:700;border-color:var(--accent)}
.c36 .bx.d{border-style:dashed;border-color:var(--accent)}
.c36 .bx small{font-family:var(--f-ui);font-size:12px;color:var(--muted);display:block;font-weight:400}
.c36 .gl{display:flex;flex-wrap:wrap;gap:5px;justify-content:center}
.c36 .gl .bx{min-width:56px}
.c36 .tl{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px;margin-top:8px}
.c36 .tl div{border:1px solid var(--line);border-radius:6px;padding:8px 10px;background:var(--paper);font-family:var(--f-text);font-size:16px}
.c36 .tl b{color:var(--accent);font-size:18px;display:block}
.c36 .tl i{font-style:normal;font-family:var(--f-ui);font-size:12.5px;color:var(--muted);display:block}
.c36 .tl span{font-family:var(--f-ui);font-size:13.5px;display:block;margin:2px 0 5px}
@media (max-width:640px){.c36 .cols:not(.seven){grid-template-columns:1fr}}
</style>'''
H='''<h2 class="ch" id="chart36">תולדות עשו · פרק לו במבט אחד</h2><div class="c36">
<h3>א. נשי עשו <small>פסוקים ב–ה</small></h3>
<p>בפרשת תולדות נזכרו שלוש נשים, וכאן נזכרו שלוש נשים, אבל רק שתיים מהן הן אותן נשים. בשתיים נשאר שם האב ונתחלף רק שם הבת. השלישית שבתולדות, יהודית, מתה בלא בנים ולא נזכרה כאן; ואהליבמה היא אישה אחרת (רשב״ם).</p>
<div class="tw"><table>
<tr><th>בפרשת תולדות</th><th>בפרשתנו</th><th>מוצאה</th><th>בניה</th></tr>
<tr><td>יְהוּדִית בַּת בְּאֵרִי הַחִתִּי<small>כו, לד</small></td><td class="no">לא נזכרה</td><td>מבנות כנען</td><td class="no">מתה בלא בנים</td></tr>
<tr><td>בָּשְׂמַת בַּת אֵילֹן הַחִתִּי<small>כו, לד</small></td><td>עָדָה בַּת אֵילוֹן הַחִתִּי<small>היא בשמת; שני שמות היו לה</small></td><td>מבנות כנען</td><td>אֱלִיפָז</td></tr>
<tr><td>מָחֲלַת בַּת יִשְׁמָעֵאל<small>כח, ט</small></td><td>בָּשְׂמַת בַּת יִשְׁמָעֵאל<small>היא מחלת</small></td><td>בת ישמעאל</td><td>רְעוּאֵל</td></tr>
<tr><td class="no">לא נזכרה</td><td>אָהֳלִיבָמָה בַּת עֲנָה בַּת צִבְעוֹן הַחִוִּי<small>האחרונה שנשא עשו</small></td><td>מבנות כנען</td><td>יְעוּשׁ, יַעְלָם, קֹרַח</td></tr>
</table></div>
<p><b>סדר הנשים:</b> בפסוק ב נמנו תחילה שתי הנשים שמבנות כנען (עדה ואהליבמה), ואחר כך בת ישמעאל. בפסוקים ד–ה, בלידת הבנים, נמנתה אהליבמה אחרונה, מפני שהיא האחרונה שנשא.</p>
<h3>ב. בני עשו ובני בניו <small>פסוקים ד–יח</small></h3>
<div class="root">עֵשָׂו</div>
<div class="cols">
<div class="col"><div class="bx w">עָדָה<small>בת אילון החתי</small></div><div class="bx s">אֱלִיפָז<small>בכור עשו</small></div>'''+gl(['תֵּימָן','אוֹמָר','צְפוֹ','גַּעְתָּם','קְנַז'])+'''<div class="bx g d">עֲמָלֵק<small>מתמנע, פילגש אליפז</small></div></div>
<div class="col"><div class="bx w">בָּשְׂמַת<small>בת ישמעאל</small></div><div class="bx s">רְעוּאֵל</div>'''+gl(['נַחַת','זֶרַח','שַׁמָּה','מִזָּה'])+'''</div>
<div class="col"><div class="bx w">אָהֳלִיבָמָה<small>בת ענה בת צבעון החוי</small></div>'''+gl(['יְעוּשׁ','יַעְלָם','קֹרַח'],'s')+'''</div>
</div>
<p style="margin-top:12px"><b>אלופי בני עשו</b> (פסוקים טו–יח) הם בני אליפז ובני רעואל, ושלושת בני אהליבמה. בין אלופי אליפז נמנה גם "אלוף קֹרַח"; אין זה קרח בן אהליבמה, אלא אחד מבני בניו של אליפז.</p>
<h3>ג. בני שעיר החורי <small>פסוקים כ–ל</small></h3>
<p>שעיר היה מאומת החורי, ובניו ישבו בארץ שעיר קודם שבא עשו לשם. שבעת בניו הם "אלופי החורי". שתי נשים מן המשפחה הזאת נכנסו לבית עשו, והן מסומנות בקו מקווקו.</p>
<div class="root">שֵׂעִיר הַחֹרִי</div>
<div class="cols seven">'''+\
col('לוֹטָן','',['חֹרִי','הֵימָם'],'<div class="bx g d">תִּמְנַע<small>אחות לוטן; פילגש אליפז, אם עמלק</small></div>')+\
col('שׁוֹבָל','',['עַלְוָן','מָנַחַת','עֵיבָל','שְׁפוֹ','אוֹנָם'])+\
col('צִבְעוֹן','',['וְאַיָּה','עֲנָה<small>שמצא את הימים</small>'],'<div class="bx g d">אָהֳלִיבָמָה<small>בת ענה בן צבעון; אשת עשו</small></div>')+\
col('עֲנָה','בן שעיר',['דִּשֹׁן','אָהֳלִיבָמָה<small>אחרת, ואינה אשת עשו</small>'])+\
col('דִּשׁוֹן','',['חֶמְדָּן','אֶשְׁבָּן','יִתְרָן','כְּרָן'])+\
col('אֵצֶר','',['בִּלְהָן','זַעֲוָן','עֲקָן'])+\
col('דִּישָׁן','',['עוּץ','אֲרָן'])+'''</div>
<p style="margin-top:12px"><b>שני "ענה" ושתי "אהליבמה":</b> ענה בן צבעון הוא אבי אהליבמה אשת עשו, ולכן נקראת "בת ענה בת צבעון". ענה בן שעיר הוא אחי צבעון, וגם לו בת ששמה אהליבמה (פסוק כה).</p>
<h3>ד. סדר השלטון בארץ שעיר <small>שלוש רשימות האלופים והמלכים</small></h3>
<div class="tl">
<div><i>פסוקים כ–ל</i><b>1. אלופי החורי</b><span>ראשי המשפחות של החורי, שמשלו בארץ שעיר קודם שירשוה בני עשו.</span>לוטן, שובל, צבעון, ענה, דישון, אצר, דישן</div>
<div><i>פסוקים טו–יח</i><b>2. אלופי בני עשו</b><span>ראשי המשפחות של בני עשו בדור הראשון.</span>לאליפז שבעה, לרעואל ארבעה, לאהליבמה שלושה</div>
<div><i>פסוקים לא–לט</i><b>3. מלכי אדום</b><span>אחר שגברו בני עשו על החורי, מלכו עליהם שמונה מלכים, זה אחר זה, כל אחד ממקום אחר.</span></div>
<div><i>פסוקים מ–מג</i><b>4. אלופי עשו</b><span>האלופים שעמדו לאדום אחר שפסקה המלכות, כל אחד על מקום אחד.</span>תמנע, עלוה, יתת, אהליבמה, אלה, פינון, קנז, תימן, מבצר, מגדיאל, עירם</div>
</div>
<h3>ה. מלכי אדום <small>פסוקים לא–לט</small></h3>
<div class="tw"><table>
<tr><th></th><th>המלך</th><th>מקומו</th><th>מה שפירש בו הכתוב</th></tr>
<tr><td>א</td><td>בֶּלַע בֶּן בְּעוֹר</td><td>דִּנְהָבָה</td><td></td></tr>
<tr><td>ב</td><td>יוֹבָב בֶּן זֶרַח</td><td>בָּצְרָה</td><td></td></tr>
<tr><td>ג</td><td>חֻשָׁם</td><td>ארץ התימני<small>ארץ הדרום</small></td><td></td></tr>
<tr><td>ד</td><td>הֲדַד בֶּן בְּדַד</td><td>עֲוִית</td><td>הכה את מדין בשדה מואב</td></tr>
<tr><td>ה</td><td>שַׂמְלָה</td><td>מַשְׂרֵקָה</td><td></td></tr>
<tr><td>ו</td><td>שָׁאוּל</td><td>רְחֹבוֹת הַנָּהָר<small>שעל נהר פרת</small></td><td></td></tr>
<tr><td>ז</td><td>בַּעַל חָנָן בֶּן עַכְבּוֹר</td><td class="no">לא נזכר</td><td></td></tr>
<tr><td>ח</td><td>הֲדַר</td><td>פָּעוּ</td><td>אשתו מְהֵיטַבְאֵל בַּת מַטְרֵד בַּת מֵי זָהָב</td></tr>
</table></div>
</div>
'''
# --- verify every vocalized word against the pesukim
d=tn.book('בראשית')
import unicodedata
def nk(s): return unicodedata.normalize('NFC',s)
corpus=' '.join(tn.clean(d[k]) for k in d if k[0]=='לו')+' '+tn.clean(d[('כו','לד')])+' '+tn.clean(d[('כח','ט')])
cw=set()
for w in corpus.split():
    w=nk(w.strip('[]()')); cw.add(w)
    # strip one-letter prefixes with their vowel
    m=re.match(r'^[ובלמ][ְ-ּ]*(.+)$',w)
    if m: cw.add(m.group(1))
bad=[]
for w in re.findall(r'[א-תְ-ׇ]+',re.sub('<small>.*?</small>','',H)):
    if not re.search('[ְ-ֻ]',w): continue
    w=nk(w)
    if w in cw: continue
    w2=w.replace('ּ','')
    if any(w2==c.replace('ּ','') for c in cw): continue
    bad.append(w)
print('not found:',bad)
s=open('vayishlach.html',encoding='utf8').read()
s=re.sub(r'<h2 class="ch" id="chart36">.*?(?=<h2 class="ch" id="haf">)','',s,flags=re.S)
s=re.sub(r'<style>\n?\.c36.*?</style>','',s,flags=re.S)
a='<h2 class="ch" id="haf">'; assert s.count(a)==1
s=s.replace(a,CSS+H+a)
n='<a href="#haf">הפטרה</a>'; assert s.count(n)==1
s=s.replace(n,'<a href="#chart36" class="sub">טבלה</a>'+n)
open('vayishlach.html','w',encoding='utf8').write(s); print('ok',len(s))
