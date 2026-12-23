# -*- coding: utf-8 -*-
import re, sys, base64, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources') + os.sep

def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def load(f):
    return clean(open(SRC + f, encoding='utf8').read())

CORP = {k: load('s25_' + k + '.txt') for k in ['by', 'sa', 'dm', 'bach', 'ma', 'taz', 'mb', 'bh', 'gra']}
for k in ['mhs', 'bht', 'dag', 'ls']:
    CORP[k] = load('s25_' + k + '.txt')

errors = []
def q(src, text):
    """verified verbatim quote"""
    t = clean(text)
    if t not in CORP[src]:
        errors.append((src, t[:60]))
    return '<span class="q">' + t + '</span>'

def render(s):
    # {{src|text}} -> verified quote
    return re.sub(r'\{\{(\w+)\|(.*?)\}\}', lambda m: q(m.group(1), m.group(2)), s, flags=re.S)

# ---------------- TOP: Beis Yosef, s"k 1, verbatim, split into steps ----------------
BY_STEPS = [
 ('א', 'דברי הטור', 'ציצית תחילה, ואחר כך תפילין',
  'ואחר שנתעטף בציצית יניח תפילין מיד מתוך דברי רבינו נראה שבתחלה מתעטף בציצית ואח"כ מניח תפילין'),
 ('א', 'נימוקי יוסף', 'שני טעמים לקדימת הציצית: שקולה כנגד כל המצוות, ותדירה',
  'וכ"כ בנמ"י בהלכות ציצית דמצות ציצית ששקולה כנגד כל המצות ראוי להקדים ועוד שהיא תדירה יותר שנוהגת בין בחול בין בשבת וי"ט ותדיר ושאינו תדיר תדיר קודם וכן מצאתי לה"ר יונה בספר היראה עכ"ל'),
 ('ב', 'נימוקי יוסף', 'אבל בטלית גדול – תפילין קודמים, שאין מעבירין על המצוות',
  'ואח"כ כתב וז"ל ומ"מ אותם שמתעטפים בטלית גדול כיון שאין דרך להתעטף אלא אחר כל המלבושים ושנתנו מקטוריהם בראשיהם מצות תפילין באה לפניהם תחלה ומברכין עליהם תחלה לפי שאין מעבירין על המצות ואפי\' אותם שאין נוהגים אלא בטלית קטן ראוי ללבוש אותו על מלבושיהם לקיים בו יפה ולא תתורו אחרי לבבכם ואחרי עיניכם עכ"ל'),
 ('ב', 'קושיית הבית יוסף', 'מדוע התפילין "באים לפניו תחילה"?',
  'ואין מבין דבריו היאך באה מצות תפילין לפניו על ידי שלבש כל מלבושיו ושנתן מקטורן בראשו לשאם יאחר הנחתם לעטיפת ציצית יהיה מעביר על המצות'),
 ('ב', 'ספר היראה לרבינו יונה', 'מה שהקדים ציצית – בטלית קטן; טלית גדול – אחר התפילין',
  'ומ"ש בשם ספר היראה הוא בטלית קטן אבל בטלית גדול אחר הנחת תפילין כתב שמתעטף בו'),
 ('א', 'האגור בשם הזוהר', 'איסור להניח תפילין קודם הציצית – ומקורו בזוהר',
  'וכתב האגור בשם ספר הזוהר שאיסור גדול מי שמניח תפילין קודם לבישת הציצית עכ"ל ונראה לי שכתב כן משום דאיתא בספר הזוהר בסוף פרשת במדבר סיני בשעתא דבר נש קאים בעי לדכאה גרמיה בקדמיתא לבתר יקבל עליה האי עול לפרשא על רישיה פרישו דמצוה לבתר אתקשר קישורא דיחודאי דאינהו תפילין'),
 ('ב', 'גדולי מקובלי ספרד', 'מי שלבש טלית קטן כבר קיים דברי הזוהר, ויכול להניח תפילין קודם הטלית הגדול',
  'ושמעתי בשם גדולי מקובלי ספרד ז"ל שמי שאין לו טלית קטן ודאי יניח טלית ואח"כ תפילין אבל מי שלבש טלית קטן יניח תפילין תחלה ואח"כ יתעטף בטלית גדול ונותנים טעם לשבח שהרי כיון שלבשו טלית קטן ואח"כ הניחו תפילין הרי כבר קיימו דברי הזוהר ואם היו רוצים לקרות ק"ש ותפלה בלא עטיפת טלית אחר היו רשאים שהרי כבר מצות ציצית ותפילין עליהם ואם אח"כ מתעטפים בטלית אחר או בכמה טליתות אינם ענין למצות תפילין'),
 ('א', 'מנהג העולם, והיוצא ממנו', 'להיזהר שלא יהיה כיס התפילין למעלה – שלא יפגע בהם תחילה',
  'ונהגו העולם להתעטף בציצית תחלה ולפי מנהגם הנותנים כיס של תפילין והטלית לתוך כיס אחד צריכים ליזהר שלא ישימו כיס התפילין למעלה כדי שלא יפגע בהם תחלה ויצטרך להניחם קודם עטיפת ציצית כדי שלא יעביר על המצות'),
 ('א', 'ביאור הבית יוסף', 'מדוע כאן מניח את התפילין שפגע בהם, ובתפילין של ראש מסלקה',
  'דאע"ג דגבי תפילין אם פגע בשל ראש תחלה יסלקנה ויניח של יד תחלה כמו שיתבאר בסימן כ"ח בס"ד שאני התם דכתיב והיו לאות על ידך והדר לטוטפות בין עיניך ודרשינן נמי מקרא דכל זמן שבין עיניך יהיו שתים ומש"ה מוטב שיעביר על המצוה משיעבור אמאי דכתיב באורייתא אבל הכא דאין לנו דמצות ציצית קודמת אלא מאסמכתא בעלמא מוטב שתדחה אסמכתא זו משיעבור על המצוה:'),
 ('ב', 'מסקנת הבית יוסף', '"הדרך הנכונה" – טלית קטן ותפילין בביתו, וטלית גדול בבית הכנסת',
  'והדרך הנכונה לברך על טלית קטן ואח"כ יניח תפילין של יד ושל ראש ואז יבא לב"ה ויתעטף בטלית גדול ובזה יצא ידי חובת רשב"י שכתב בספר הזוהר פרשת ואתחנן שצריך שיהא לבוש ציצית ותפילין בצאתו מפתח ביתו לילך לב"ה'),
 ('ב', 'לשון הזוהר', 'הנכנס לבית הכנסת בלי תפילין וציצית',
  'ומאן דעייל לבי כנישתא כד נפיק מתרעיה ולא תפילין ברישיה וציצית בלבושיה ואמר אשתחוה אל היכל קדשך ביראתך קב"ה אמר אן הוא מוראי ודא אסהיד סהדותא דשיקרא ע"כ'),
 ('ב', 'ספר היראה לרבינו יונה', 'וכך הוא סדרו של רבינו יונה',
  'וכך הם דברי ה"ר יונה בספר היראה שכתב ויהיה לו טלית קטן וילבש אותו מיד בלא ברכה אם לא רחץ ידיו ואח"כ כתב וירחץ בנקיון כפיו ויברך מיד על מצות ציצית בטלית שלבש אם לא בירך בהתעטפו ואח"כ יניח תפילין ויבא לבית הכנסת וישב במקומו אם יש לו עוד טלית יתכסה בו ויברך להתעטף בציצית:'),
]
# verify: the steps, joined, are exactly the Beis Yosef's s"k 1, nothing added, dropped or moved
raw = open(SRC + 's25_by.txt', encoding='utf8').read()
sk1 = clean(raw.split('<h4>סעיף קטן א</h4>')[1].split('<h4>')[0])
joined = clean(' '.join(s[3] for s in BY_STEPS))
if joined != sk1:
    import difflib
    for i, (a, b) in enumerate(zip(joined.split(), sk1.split())):
        if a != b:
            errors.append(('BY-ORDER', ' '.join(joined.split()[i-3:i+3]) + ' // ' + ' '.join(sk1.split()[i-3:i+3]))); break
    else:
        errors.append(('BY-LEN', str(len(joined)) + ' vs ' + str(len(sk1))))

# ---------------- MIDDLE: Shulchan Aruch ----------------
SA = [
 ('א', 'אחר שלבש טלית מצוייץ יניח תפילין שמעלין בקדש והמניחים כיס התפילין והטלית לתוך כיס אחת צריכין ליזהר שלא יניחו כיס התפילין למעלה כדי שלא יפגע בהם תחלה ויצטרך להניחם קודם הטלית כדי שלא יעבור על המצו\':',
  'מיהו אם תפילין מזומנים בידו ואין לו ציצית אין צריך להמתין על הציצית אלא מניח תפילין וכשמביאים טלית מעטפו [דברי עצמו]:'),
 ('ב', 'מי שהוא זהיר בטלית קטן ילבשנו ויניח תפילין בביתו וילך לבוש בציצית ומוכתר בתפילין לבית הכנסת ושם יתעטף בטלי\' גדול:',
  'והעולם נהגו להתעטף אף בטלי\' גדול קוד\' ולברך עליו ואחר כך מניח התפילין והולך לבית הכנס\':'),
]
for n, m, r in SA:
    for t in (m, 'הגה ' + r):
        if clean(t) not in CORP['sa']:
            errors.append(('SA', t[:50]))

# ---------------- BOTTOM: the topics the mefarshim discuss ----------------
TOPICS = [
('א', [
 ('"שמעלין בקודש" – מה פירושו, ומה טעם הקדימה',
  [
   ('היסוד', 'השולחן ערוך נותן טעם לסדר – ציצית ואחר כך תפילין: "שמעלין בקדש". ואילו בבית יוסף (למעלה) הטעמים הם אחרים: שהציצית שקולה כנגד כל המצוות, ושהיא תדירה.'),
   ('הקושיא', '<b>דגול מרבבה:</b> {{dag|משמעות הדברים לפי שהתפילין יש בהם קדושה יותר מציצית לכך מקדים הציצית לפי שמעלין בקודש דהדבר תמוה דאדרבא משום קדושתו היה להקדימו ומשנה מפורשת בפרק כל התדיר כל המקודש מחבירו קודם את חבירו}}.'),
   ('היישוב', '<b>ביאור הלכה</b> (בשם אליה רבה והגר"א): {{bh|על האדם קאי שצריך לילך מדרגא לדרגא ולהתעלות בקדושה כי מתחלה הוא רק מכסה את עצמו בכיסוי של מצוה וע"י התפילין הוא מקשר את עצמו בקשר היחוד והקדושה}}. כלומר: אין הכוונה לסדר הקדימה בין שני דברים שבקדושה, אלא שהאדם עצמו עולה ממדרגה למדרגה. וכן ציין <b>הגר"א</b> שדברי המחבר הם {{gra|ע"פ הזוהר}} – הוא הזוהר שהביא הבית יוסף: תחילה "פרישו דמצוה" על ראשו, ואחר כך "קישורא דיחודא".'),
   ('טעם נוסף', '<b>ב"ח:</b> {{bach|לפי שציצית באים כדי לזכור כל המצות אבל התפילין היא מצוה יחידית ומה שכולל כל המצות הוא קודם בזמן וקודם במעלה ועוד כי ע"י קיום מצות ציצית הוא נזכר לקיים מצות תפילין}}.'),
   ('כלל הדבר', '<b>לבושי שרד:</b> כל הטעמים הללו אינם אלא אסמכתא – {{ls|טעם זה הוא בב"י והוא אסמכתא בעלמא וכן הטעם שבש"ע שמעלין בקודש הוא גם כן רק אסמכתא}}. ולכן, כמו שכתב הבית יוסף, כשפגע בתפילין תחילה – הקדימה נדחית מפני "אין מעבירין על המצוות".'),
  ]),
 ('התפילין עדיין בתוך כיסם – האם שייך בהם "אין מעבירין על המצוות"',
  [
   ('היסוד', '"אין מעבירין על המצוות" – מצוה שבאה לפניו תחילה, אינו מניחה ופונה למצוה אחרת (הגר"א ציין: {{gra|יומא ל"ג והרבה מקומות בש"ס}}). מכוח זה פסק השולחן ערוך שיש להיזהר שלא יהיה כיס התפילין מונח למעלה.'),
   ('דעת המגן אברהם', '{{ma|צל"ע דנ"ל דאין קפידא בזה כיון דהתפילין עדיין בתוך כיסן וכ"מ סי"א}}. וביאר <b>מחצית השקל</b> את ראייתו מסעיף י"א: שם נאסר להוציא תפילין של ראש מהתיק קודם של יד, ולא נאמר בזה טעם "אין מעבירין"; ומוכח – {{mhs|כ"ש שעדיין מכוסין בכיסן דליכ\' משום מעביר ע"ה}}.'),
   ('החולקים', '<b>ביאור הלכה:</b> {{bh|ומהלבוש והב"ח והט"ז סק"י משמע דאין לחלק בזה וכ"כ בנשמת אדם}}, ומסיק: {{bh|קשה מאוד להקל כהמ"א אחרי דרבים חולקין עליו}}. ועוד כתב שגם המגן אברהם לא הקל אלא כשלא נגע בתפילין כלל אלא על ידי הכיס; אבל {{bh|בזה שהם ממש בידו או שלפי הושטת ידו הם מזומנין לפניו תחלה מה יועיל במה שהם עדיין בתוך הכיס}}.'),
   ('למעשה', '<b>משנה ברורה</b> (ס"ק ג–ה): {{mb|אפילו לא יאחוז בהם בידו רק לפי הושטת ידו הם מונחין לפניו תחלה אין מעבירין עליהם וצריך להקדימן}}; וכל זה {{mb|דוקא אם רוצה להניח עתה התפילין}}. וכן אם התפילין בחדר שלפניו והטלית בחדר אחר – {{mb|צריך להניח תפילין ברישא}}. {{mb|ואם עבר והניחם מידו ונטל הטלית שוב אסור לעזבו וליטול התפילין}}.'),
   ('ומה אם מתבייש', '<b>ביאור הלכה</b> נסתפק במי שאירע לו כן בבית הכנסת ברבים ומתבייש להניח תפילין קודם הטלית, אם יש להקל; ונוטה להחמיר – ש"אין מעבירין" הוא דין תורה ואינו נדחה מפני גנאי קטן – וסיים: {{bh|ואעפ"כ צ"ע}}.'),
  ]),
 ('תפילין מזומנים לפניו ואין לו ציצית (הגהת הרמ"א)',
  [
   ('היסוד', 'הרמ"א הוסיף מדעת עצמו: מי שהתפילין לפניו והציצית עדיין לא – אינו ממתין. מקורו ב<b>דרכי משה:</b> {{dm|ונראה דמכל שכן אם אין הטלית לפניו דא"צ להמתין אלא מניח תפילין וכשמגיע לו טלית מניחו ואע"ג דזה הוא דבר פשוט מ"מ רבים טועים בו ולכן כתבתי דין זה}}.'),
   ('הטעם', '<b>מגן אברהם</b> (ס"ק ב): {{ma|וכ"ה ביבמות דף ל"ט כל שהויי מצוה לא משהינן אף על פי שי"ל שיעשה אח"כ המצוה יותר מן המובחר}}. וביאר <b>מחצית השקל:</b> שם שנינו שמצוה בגדול לייבם, ואם הגדול במדינת הים – אין ממתינים לו, אלא הקטן מייבם או חולץ מיד; {{mhs|וכל שיש לקרב עשיי\' המצוה עדיף טפי}}.'),
   ('ובתדיר', '<b>משנה ברורה</b> (ס"ק ז): {{mb|וכן בתדיר ושאינו תדיר דקי"ל דתדיר קודם אם אין התדיר לפנינו א"צ להמתין}}. ו(ס"ק ו): {{mb|אפילו הוא הולך בלי ד\' כנפות וכ"ש לפי מנהגנו דכל אחד זהיר בט"ק}}.'),
  ]),
 ('דינים שנוספו באחרונים על סעיף זה',
  [
   ('טלית שחיובה מדרבנן', '<b>משנה ברורה</b> (ס"ק א): {{mb|ואפילו אם הטלית אינו חייב אלא מדרבנן כגון שאולה אחר שלשים יום וכנ"ל בסימן י"ד וכל כה"ג ג"כ יש להקדימו לתפילין}}.'),
   ('אין ידו משגת לקנות שניהם', '<b>באר היטב:</b> {{bht|הרב בשיורי כנה"ג פסק דמי שאין ידו משגת לקנות ציצית ותפילין דציצית קודם}}, ושאר האחרונים {{bht|כולם כאחד חלקו עליו ופסקו דתפילין קודם}}. וכן הכריע <b>המשנה ברורה</b> (ס"ק ב), וטעמו: {{mb|כי ציצית הוא רק מצוה אם יש לו טלית של ד\' כנפות ותפילין הוא חובה}}.'),
   ('הסומך על תפילין שאולים', '<b>ב"ח:</b> {{bach|ולא כמקצת בני אדם בזמנינו שאין להם תפילין וסומכין על חבריהם שמשאילין להם תפילין לאחר שיוצאין י"ח}}, שפעמים רבות יגיע זמן קריאת שמע ותפילה ואין תפילין בידו – {{bach|ועונשו גדול}}. והביאו המשנה ברורה (ס"ק ב).'),
  ]),
]),
('ב', [
 ('דברי הנימוקי יוסף שהבית יוסף כתב עליהם "ואין מבין דבריו"',
  [
   ('היסוד', 'הנימוקי יוסף כתב שבטלית גדול – שמתעטפים בו רק אחר כל המלבושים – התפילין "באים לפניהם תחילה". והבית יוסף (למעלה) תמה: מה ענין לבישת המלבושים לכך שהתפילין באים לפניו תחילה?'),
   ('יישוב הדרכי משה', '{{dm|ואיני יודע מה קשה לו דהרי מניח תפילין על זרועו ואם מניח תפילין קודם שלובש מלבושיו הרי התפילין קודמין}}. כלומר: התפילין מונחים על הזרוע עצמה, וממילא זמנם קודם גמר הלבישה; והטלית הגדול בא רק אחר כל המלבושים – נמצא שמצוַת התפילין באה לפניו תחילה.'),
   ('יישוב הט"ז', 'הנימוקי יוסף סובר שעיקר העטיפה הוא על הראש, והטלית מעוטף מעל המקטורן שבראשו; ואם יתעטף תחילה – {{taz|כשירצ\' אח"כ להניח תפילין יצטרך להסיר הטלית עם המקטורן מראשו וזהו כמעבירין על המצות דהיינו מצות ציצית שהוא כבר על ראשו}}. ולפי מנהגנו (שברמ"א) אין בזה קושיא: {{taz|אע"פ שמעביר קצת הטלית מעל ראשו מ"מ אינו מעביר על מצות ציצית שעליו}}.'),
  ]),
 ('עיקר הסעיף – לצאת מפתח ביתו לבוש בציצית ומוכתר בתפילין',
  [
   ('היסוד', '<b>ביאור הלכה</b> (מביאור הגר"א): {{bh|כי כתוב בזוהר שמצוה לילך מפתח ביתו בציצית ותפלין וע"כ אם איננו זהיר בט"ק מוכרח ע"י זה ללבוש בביתו קודם התפלין הט"ג אבל אם הוא זהיר בט"ק יוכל לצאת כ"ז ע"י הטלית קטן והט"ג יוכל ללבשו בביהכנ"ס וכ"ש אם ירצה להתעטף גם בט"ג בביתו}}.'),
   ('"בביתו" דוקא', '<b>מגן אברהם:</b> {{ma|דוקא כדי שיצא מפתח ביתו בציצית ותפילין (כ"ה בזוהר ובכוונות)}}. (דברים אלו נדפסו במגן אברהם ס"ק ג על הגהת הרמ"א שבסעיף א; וכתבו <b>מחצית השקל</b> ו<b>לבושי שרד</b> שטעות סופר היא, ומקומם כאן, על "ויניח תפילין בביתו".)'),
   ('מעלת הדבר', '<b>דרכי משה</b> הוסיף מהרקנאטי בשם הזוהר, על היוצא מפתח ביתו בעטיפה של מצוה ותפילין בראשו: {{dm|שכינתא אזדמנא עליה ותרין מלאכים דקיימו עליה חד מימיניה וחד משמאליה כולהו מלוין ליה עד בי כנישתא ומברכין ליה}}.'),
  ]),
 ('כשאינו יכול ללכת בתפילין מביתו',
  [
   ('מבואות מטונפים, או נכרים ברחוב', '<b>משנה ברורה</b> (ס"ק ח): {{mb|ואם יודע שילך דרך מבואות המטונפות או שמצויין נכרים ברחוב יניחם בחצר בית הכנסת ואם אי אפשר יניחם בביתו ויכסם בכובעו או בידו}}. וב<b>באר היטב</b> הביא מאליה רבה בשם כנסת הגדולה {{bht|דאפי\' כשיש מבואות מטונפות יניחם בביתו ויכסה התפילין}}.'),
   ('המשכים לבית הכנסת קודם אור הבוקר', '<b>מגן אברהם</b> הביא תשובת מהר"ם מלובלין: מי שקיבל עליו בקנס לילך לתהלים קודם אור הבוקר, ורוצה לחזור בו מפני שאינו יכול לילך בציצית ותפילין – {{ma|הרשות בידו לחזור דדמי לנדרי שגגות}}; וכן הביא שמטעם זה לא היה האר"י מעשרה ראשונים. והמגן אברהם עצמו סיים: {{ma|ונ"ל דצריך התרה}}. ו<b>מחצית השקל</b> הביא שבתשובת נחלת שבעה חולק: אין כוונת הזוהר אלא ביוצא כשכבר האיר היום, {{mhs|אבל כשיוצ\' קודם אור היום דעדיין א"א להניח ציצית ותפילין ל"ל בה}}.'),
   ('למעשה', '<b>משנה ברורה</b> (ס"ק ח): {{mb|במשכים קודם אור הבוקר ובא לבהכ"נ לא שייך אזהרת הזוהר דעדיין לא מטי זמן חיובא. ומ"מ כשיאור היום יותר טוב שיצא לחצר בהכ"נ וילבשם שם ויכנס אח"כ לבהכ"נ}}.'),
  ]),
 ('בא הטלית הגדול לידו בביתו, קודם התפילין',
  [
   ('הדין', '<b>מגן אברהם</b> (ס"ק ד): {{ma|ונ"ל דאע"פ שבא הטלית גדול לידו קודם שהניח תפילין א"צ להתעטף בו בביתו כיון שאין דעתו ללובשו כאן}}. ואין בזה "אין מעבירין", כיון שאין בדעתו לקיים את המצוה הזאת עכשיו. וכן פסק המשנה ברורה (ס"ק ט).'),
   ('הדמיון', '<b>מחצית השקל:</b> דומה לדין סימן קס"ח, שמי שלפניו פרוסה וככר שלם מברך על השלם – ודוקא כשדעתו לאכול משניהם; {{mhs|אבל אם אינו רוצה לאכול כ"א מאחד יבצע עליו אע"ג דהשני חביב וחשוב}}.'),
  ]),
 ('מנהג העולם (הגהת הרמ"א) – להתעטף גם בטלית גדול בביתו',
  [
   ('היסוד', 'הרמ"א כתב שהעולם נהגו להתעטף בביתם אף בטלית הגדול, קודם התפילין, ואחר כך הולכים לבית הכנסת. וכתב <b>הגר"א</b> שאין זה חולק על המחבר: המחבר בא לומר שאין צריך להתעטף בטלית גדול קודם התפילין וקודם ההליכה, שיוצאים בטלית קטן – {{gra|וכ"ש אם רוצה להתעטף בטלית גדול קודם}}.'),
   ('הברכה', '<b>משנה ברורה</b> (ס"ק יא): {{mb|פי\' ברכת להתעטף ויכוין לפטור בברכה זו גם הט"ק}}.'),
   ('במקום שנכרים מצויים', '<b>מגן אברהם</b> (ס"ק ה): {{ma|ובמקום שמצוים עכו"ם ברחוב לכ"ע יתעטף בחצר בה"כ}}. וכן במשנה ברורה (ס"ק י).'),
  ]),
]),
]

# ---------------- HTML: three bands on every page ----------------
def font(path):
    return base64.b64encode(open(path, 'rb').read()).decode()
FD = 'node_modules/@fontsource/'
faces = ''
for fam, pkg, ws in [('Frank', 'frank-ruhl-libre', [400, 500, 700]), ('David', 'david-libre', [400, 500, 700])]:
    for w in ws:
        faces += "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');}\n" % (
            fam, w, font(FD + '%s/files/%s-hebrew-%d-normal.woff2' % (pkg, pkg, w)))
CSS = faces + '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:'Frank',serif;direction:rtl;color:#111;font-size:11.6pt;line-height:1.46}
#src{position:absolute;visibility:hidden;width:180mm}
.page{width:210mm;height:297mm;padding:11mm 15mm 11mm 15mm;display:flex;flex-direction:column;overflow:hidden;break-after:page;position:relative}
.page:last-child{break-after:auto}
.rh{display:flex;justify-content:space-between;font-size:9.3pt;color:#555;border-bottom:.5pt solid #aaa;padding-bottom:.8mm;margin-bottom:1.5mm}
.title{text-align:center;margin-bottom:1mm}
.title .bsd{text-align:right;font-size:9pt;color:#444}
.title h1{font-weight:700;font-size:22pt;margin:0;color:#16335b;line-height:1.2}
.title .sub{font-size:11.5pt;color:#8a5a00;font-weight:500}
.title .simhead{font-size:11.5pt}
.title .simhead b{font-size:13.5pt;color:#16335b}
.band{display:flex;align-items:center;gap:2.5mm;margin:1.2mm 0 1mm}
.band .t{font-weight:700;font-size:11.5pt;white-space:nowrap}
.band .l{flex:1;height:0;border-top:1.4pt solid}
.b1 .t{color:#16335b}.b1 .l{border-color:#16335b}
.b3 .t{color:#1f5a3a}.b3 .l{border-color:#1f5a3a}
.region{overflow:hidden}
/* top */
.step{display:grid;grid-template-columns:24mm 1fr 9mm;gap:0 2.5mm;padding:1mm 0;border-bottom:.4pt dotted #9aa}
.step.cont{border-top:none}
.step .lab{font-weight:700;font-size:9.6pt;color:#16335b;line-height:1.25;padding-top:.6mm}
.step .hd{font-size:9.6pt;color:#8a5a00;font-weight:500;line-height:1.25}
.step .tx{font-family:'David';font-size:12pt;line-height:1.42;text-align:justify}
.step .sf{font-size:8.3pt;color:#16335b;text-align:center;border-right:1.3pt solid #16335b;padding-right:.8mm;line-height:1.15;display:flex;flex-direction:column;justify-content:center}
.step .sf b{font-size:11pt;display:block}
.num{font-weight:700;margin-left:1mm}
/* middle */
.sa{border-top:1.6pt solid #8a5a00;border-bottom:1.6pt solid #8a5a00;padding:1.2mm 2mm 1.4mm;margin:2mm 0 1.2mm}
.sa .cap{font-size:9.3pt;font-weight:700;color:#8a5a00;text-align:center;letter-spacing:.5px;margin-bottom:.3mm}
.sa p{margin:.5mm 0;font-size:13pt;line-height:1.42;text-align:justify;font-weight:500}
.sa .n{font-weight:700;color:#8a5a00;margin-left:1.2mm}
.sa .rema{font-family:'David';font-weight:400;font-size:11.6pt}
.sa .rema i{font-style:normal;font-weight:700;color:#8a5a00}
/* bottom */
.seif{font-weight:700;color:#1f5a3a;font-size:11.5pt;margin:1.2mm 0 .4mm;text-align:center}
h3.tp{font-size:11.6pt;margin:1.4mm 0 .6mm;color:#111;font-weight:700;border-right:2.2pt solid #1f5a3a;padding-right:2mm;line-height:1.3}
h3.tp span{color:#1f5a3a;margin-left:1.2mm}
.pt{margin:0 0 .8mm;text-align:justify;font-size:11.1pt;line-height:1.42;padding-right:4.2mm}
.pt .k{font-weight:700;color:#1f5a3a;font-size:10pt;margin-left:1.2mm}
.q{font-family:'David';font-size:11.7pt}
'''
nums = ['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא','יב','יג','יד']
top = []
for i, (sf, lab, hd, tx) in enumerate(BY_STEPS):
    top.append('<div class="step blk" data-split="tx"><div class="lab"><span class="num">%s.</span>%s</div><div><div class="hd">%s</div><div class="tx">%s</div></div><div class="sf">סעיף<b>%s</b></div></div>' % (nums[i], lab, hd, tx, sf))
sa = ['<div class="sa"><div class="cap">שולחן ערוך</div>']
for n, m, r in SA:
    sa.append('<p><span class="n">%s.</span>%s <span class="rema"><i>הגה:</i> %s</span></p>' % (n, m, r))
sa.append('</div>')
bot = []
for sf, topics in TOPICS:
    bot.append('<div class="seif blk hdr">— סעיף %s —</div>' % sf)
    for j, (title, pts) in enumerate(topics):
        bot.append('<h3 class="tp blk hdr"><span>%s.</span>%s</h3>' % (nums[j], title))
        for k, body in pts:
            bot.append('<div class="pt blk" data-split="self"><span class="k">%s ·</span>%s</div>' % (k, render(body)))
TITLE = ('<div class="title"><div class="bsd">בסייעתא דשמיא</div><h1>שולחן ערוך בבהירות</h1>'
         '<div class="sub">אורח חיים · הלכות תפילין</div>'
         '<div class="simhead"><b>סימן כ״ה</b> · דיני תפילין בפרטות, ובו י״ג סעיפים · סעיפים א–ב</div></div>')
JS = r'''
const heb=['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא','יב'];
const topQ=[...document.querySelectorAll('#stop > .blk')], botQ=[...document.querySelectorAll('#sbot > .blk')];
const saHTML=document.getElementById('ssa').innerHTML, titleHTML=document.getElementById('stitle').innerHTML;
const out=document.getElementById('out');
function words(el){const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n=0,t;while(t=w.nextNode()){n+=(t.nodeValue.match(/\S+/g)||[]).length}return n}
function target(b){return b.dataset.split==='tx'?b.querySelector('.tx'):b}
// keep first n words / drop first n words inside target
function cut(b,n,keep){const c=b.cloneNode(true);const el=target(c);const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let cnt=0,t,nodes=[];while(t=w.nextNode())nodes.push(t);
  for(const t of nodes){const parts=t.nodeValue.split(/(\s+)/);let a='',b2='';for(const p of parts){if(/\S/.test(p)){if(cnt<n)a+=p;else b2+=p;cnt++}else{if(cnt<n||(cnt===n&&b2===''))a+=p;else b2+=p}}
    t.nodeValue=keep?a:b2}
  if(!keep){c.classList.add('cont');const l=c.querySelector('.lab');if(l)l.innerHTML='';const h=c.querySelector('.hd');if(h)h.remove();const k=c.querySelector('.k');if(k)k.remove();
    c.querySelectorAll('b').forEach(x=>{if(!x.textContent.trim()&&!x.closest('.sf'))x.remove()})}
  return c}
function fill(region,queue,budget){ // returns nothing; mutates queue
  while(queue.length){const b=queue[0];region.appendChild(b);
    if(region.scrollHeight<=budget+0.5){queue.shift();continue}
    region.removeChild(b);
    if(b.dataset.split){const N=words(target(b));let lo=0,hi=N-1;
      while(lo<hi){const mid=Math.ceil((lo+hi)/2);const c=cut(b,mid,true);region.appendChild(c);const ok=region.scrollHeight<=budget+0.5;region.removeChild(c);if(ok)lo=mid;else hi=mid-1}
      if(lo>=8&&N-lo>=5){region.appendChild(cut(b,lo,true));queue[0]=cut(b,lo,false)}}
    break}
  // no header left dangling at the end of a region
  while(region.lastElementChild&&region.lastElementChild.classList.contains('hdr')&&queue.length){queue.unshift(region.lastElementChild);region.removeChild(region.lastElementChild)}
}
function H(q){const m=document.getElementById('meas');m.innerHTML='';q.forEach(b=>m.appendChild(b.cloneNode(true)));return m.scrollHeight}
let pno=0;
while(topQ.length||botQ.length){pno++;
  const pg=document.createElement('div');pg.className='page';
  pg.innerHTML=(pno===1?titleHTML:'<div class="rh"><span>שולחן ערוך בבהירות</span><span>הלכות תפילין · סימן כ״ה</span><span>'+heb[pno-1]+'</span></div>')
    +(topQ.length?'<div class="band b1"><span class="t">בית יוסף</span><span class="l"></span></div><div class="region top"></div>':'')
    +saHTML+'<div class="band b3"><span class="t">נושאי הכלים</span><span class="l"></span></div><div class="region bot"></div>';
  out.appendChild(pg);
  const st=getComputedStyle(pg);const inner=pg.clientHeight-parseFloat(st.paddingTop)-parseFloat(st.paddingBottom);
  let used=0;[...pg.children].forEach(c=>{const s=getComputedStyle(c);used+=c.offsetHeight+parseFloat(s.marginTop)+parseFloat(s.marginBottom)});
  let avail=inner-used-10;
  const tr=pg.querySelector('.top'),br=pg.querySelector('.bot');
  let th=0;
  if(tr){const ht=H(topQ),hb=H(botQ);let f=ht/(ht+hb);let budget=Math.max(avail*f,Math.min(ht,avail*0.25));if(!botQ.length)budget=avail;
    fill(tr,topQ,budget);th=tr.scrollHeight;
    if(!tr.children.length){tr.previousElementSibling.remove();tr.remove();avail+=0}}
  fill(br,botQ,avail-th);
  if(pno>20)break;
}
document.getElementById('src').remove();document.body.dataset.done=pno;
'''
html = ('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
        '<div id="src"><div id="stitle">' + TITLE + '</div><div id="stop">' + ''.join(top) + '</div><div id="ssa">' + ''.join(sa) +
        '</div><div id="sbot">' + ''.join(bot) + '</div><div id="meas" class="region"></div></div><div id="out"></div><script>' + JS + '</script></body></html>')
if errors:
    print('ERRORS:'); [print('  ', e) for e in errors]; sys.exit(1)
open('s25b.html', 'w', encoding='utf8').write(html)
from playwright.sync_api import sync_playwright
out = 'שולחן ערוך בבהירות - תפילין סימן כה סעיפים א-ב - עמוד מחולק לשלושה.pdf'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.on('console', lambda m: print('JS:', m.text)); pg.on('pageerror', lambda e: print('JSERR:', e))
    pg.goto('file://' + os.path.abspath('s25b.html')); pg.wait_for_function('document.body.dataset.done', timeout=60000)
    print('pages', pg.evaluate('document.body.dataset.done'))
    # integrity: all words of both streams are still present, in order
    print('toplen', pg.evaluate("[...document.querySelectorAll('.top .tx')].map(e=>e.textContent).join(' ').replace(/\\s+/g,' ').trim().length"))
    open('top_out.txt','w').write(pg.evaluate("[...document.querySelectorAll('.top .tx')].map(e=>e.textContent).join(' ')"))
    open('bot_out.txt','w').write(pg.evaluate("[...document.querySelectorAll('.bot .pt')].map(e=>e.textContent).join(' ')"))
    pg.pdf(path=out, format='A4', print_background=True, prefer_css_page_size=True)
    b.close()
norm = lambda s: re.sub(r'\s+', '', s)
print('BY intact:', norm(open('top_out.txt').read()) == norm(' '.join(s[3] for s in BY_STEPS)))
exp = ''.join(k + ' ·' + re.sub(r'<[^>]+>', '', render(body)) for sf, tps in TOPICS for t, pts in tps for k, body in pts)
print('nosim intact:', norm(open('bot_out.txt').read()) == norm(exp))
print('OK', out)
