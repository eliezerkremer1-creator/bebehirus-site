# -*- coding: utf-8 -*-
# משנה בבהירות – המהלך החדש: המשנה לבדה, מסודרת לפי העניין, ולצדה הרע"ב,
# כשהחלקים שמפרשים את דברי המשנה עצמה באות כהה.
# Usage: python3 build_rav.py <mishnah.txt> <rav.txt>   -> index.html
import io, re, sys
MISH, RAV = sys.argv[1], sys.argv[2]
HEB = ['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא']

# --- line starts for each mishnah (word index); 'B' = blank line (new stage of the inyan)
BREAKS = {
 1: [0,2,8,12,'B',16,23,26,30,33],
 2: [0,1,7,13,'B',16,21,25,30,'B',33,36,42,'B',45,49,53,'B',61,65,72,'B',75,79,83,88],
 3: [0,4,9,'B',14,19,27,'B',30,37,'B',43,47,51,59],
 4: [0,7,'B',11,17],
 5: [0,5,'B',9,14,19],
 6: [0,8,11,'B',17,21,25],
 7: [0,8,'B',10,16,'B',20,28],
 8: [0,5,10,'B',17,22],
 9: [0,8,'B',14,20],
 10: [0,6,'B',8,10,14,17,23],
 11: [0,4,13,'B',17,'B',25,30],
}
# --- the parts of the Bartenura that explain the Mishnah's own words (exact source text, in order)
DARK = {
 1: ["פעמים בזה ופעמים בזה כדמפרש ואזיל",
     "ותקנו שהכרכים המוקפים חומה מימות יהושע אע''פ שאין להם חומה עכשיו יקראו בט''ו כמו שושן",
     "כלומר מאחר שמוקפין קורין בט''ו ושאין מוקפין בי''ד הכל בכלל, והיכי משכחת תו י''א י''ב וי''ג, אלא שהכפרים נתנו להם רשות להקדים קריאתן ליום הכניסה יום ב' בשבת שלפני י''ד, או ה' בשבת, שהן יום הכניסה שהכפרים מתכנסים בעיירות למשפט, לפי שב''ד יושבים בב' וה' בתקנת עזרא. א''נ מתכנסין הכפרים לעיירות בב' וה' לשמוע קריאת התורה, והכפרים אינם בקיאים כל כך לקרות וצריכים שיקראנה להם אחד מבני העיר"],
 2: ["י''ד. בע''ש. עיירות ומוקפין קורין בו ביום, שאין קריאת מגילה בשבת",
     "י''ד. באחד בשבת כפרים מקדימין ליום הכניסה. דה''ל י''א."],
 3: ["של בית הכנסת, שבטלים ממלאכתן ונזונים משל צבור כדי להיות מצויין תמיד בשעת התפילה בבהכ''נ",
     "בזמנים של מגילה אמרו מקדימין אם חל זמן קריאתה בשבת",
     "שהיו משפחות לישראל שקבועים להם ימים בכל שנה להביא עצים למקדש לצורך המערכה, ומביאין קרבן עצים עמהם עולות נדבה, אם חל להיות בשבת מאחרים ליום מחר",
     "אם חל א' מהן להיות בשבת",
     "אם חל י''ט בשבת דוחין שלמי חגיגה למחר",
     "וכן הקהל את העם, שהיה המלך קורא בספר משנה תורה, וכל העם חייבין לבא ולהביא את טפם",
     "ובשבת אי אפשר ודוחין אותו למחר"],
 4: ["הכי קאמר אין בין ארבעה עשר וחמשה עשר של אדר ראשון לארבעה עשר וחמשה עשר של אדר שני, אלא מקרא מגילה ומתנות לאביונים"],
 5: ["שבת יש בה מיתת ב''ד"],
 6: ["אין מודר הנאה חמור ממודר מאכל אלא דריסת הרגל, שמודר הנאה אסור לו ליכנס בתוך שלו ומודר מאכל מותר",
     "מותר להשאילן למודר מאכל",
     "האומר הרי עלי עולה, ולאחר זמן הפרישה ונאבדה, חייב באחריותה",
     "האומר הרי זו עולה , ונאבדה, אינו חייב באחריותה"],
 7: ["בין ביום א' בין בשני ימים רצופים. וכן ג' ראיות בין ביום א' בין בג' ימים רצופים, או ב' ביום א' וא' למחר",
     "שזב הרואה ב' ראיות אינו טעון קרבן",
     "שטעון הסגר",
     "שטמאו הכהן לגמרי",
     "אין בין טהור מתוך הסגר לטהור מתוך החלט אלא תגלחת וצפרים"],
 8: ["בכתב של כל אומה ובלשון של כל אומה"],
 9: ["כהנים ששמשו בבית שני, ואף בבית ראשון מן יאשיהו ואילך שנגנזה צלוחית של שמן המשחה בימיו, ולא היו כהנים גדולים אלא בלבישת הבגדים בלבד",
     "כהן משוח שהורה היתר בדבר שזדונו כרת, ועשה כהוראתו, מביא פר",
     "כהן גדול שאירע בו פסול ומינו אחר תחתיו ועבר פסולו וחזר לעבודתו, והעבירו הבא תחתיו. הראשון קרוי משמש, והשני עבר",
     "שא''א להביא שתים. וכן עשירית האיפה חביתי כהן גדול שבכל יום שא''א להביא שתים"],
 10: ["בשעת היתר הבמות מיירי. במה גדולה היא במת צבור שהיתה בנוב וגבעון",
      "של כל יחיד ויחיד, שכל אחד היה עושה במה לעצמו"],
 11: ["בכל מקום שיכול לראות משם את שילה",
      "כשחרבה שילה הותרו הבמות"],
}

# --- the biur meshulav: (words of the Mishnah, gloss that comes right after them). The gloss is taken from the
# Bartenura's dark parts, in his words where they fit, shortened/opened where they don't. '<' = gloss comes before the words.
GUF = {
 1: [("בַּחֲמִשָּׁה עָשָׂר,", "פעמים בזה ופעמים בזה"),
     ("מִימוֹת יְהוֹשֻׁעַ בִּן נוּן,", "אף על פי שאין להם חומה עכשיו"),
     ("קוֹרִין בְּאַרְבָּעָה עָשָׂר,", "והרי הכל בכלל, והיכן נמצא עוד אחד עשר, שנים עשר ושלושה עשר?"),
     ("לְיוֹם הַכְּנִיסָה.", "יום שני בשבת שלפני ארבעה עשר, או חמישי בשבת, שהכפרים מתכנסים בעיירות למשפט, לפי שבית דין יושבים בשני ובחמישי בתקנת עזרא; או לשמוע קריאת התורה, והכפרים אינם בקיאים כל כך לקרות, וצריכים שיקראנה להם אחד מבני העיר")],
 2: [("וַעֲיָרוֹת גְּדוֹלוֹת וּמֻקָּפוֹת חוֹמָה קוֹרִין בּוֹ בַּיּוֹם.", "שאין קריאת מגילה בשבת"),
     ("חָל לִהְיוֹת אַחַר הַשַּׁבָּת, כְּפָרִים מַקְדִּימִין לְיוֹם הַכְּנִיסָה,", "שהוא אחד עשר")],
 3: [("עֲשָׂרָה בַּטְלָנִים.", "של בית הכנסת, שבטלים ממלאכתן ונזונים משל צבור, כדי להיות מצויין תמיד בשעת התפילה בבית הכנסת"),
     ("בְּאֵלּוּ אָמְרוּ,", "בזמנים של מגילה"),
     ("מַקְדִּימִין וְלֹא מְאַחֲרִין.", "אם חל זמן קריאתה בשבת"),
     ("אֲבָל זְמַן עֲצֵי כֹּהֲנִים", "והעם, שהיו משפחות לישראל שקבועים להם ימים בכל שנה להביא עצים למקדש לצורך המערכה, ומביאין עמהם עולות נדבה"),
     ("וַחֲגִיגָה", "שלמי חגיגה של יום טוב"),
     ("וְהַקְהֵל,", "את העם, שהיה המלך קורא בספר משנה תורה, וכל העם חייבין לבא ולהביא את טפם"),
     ("מְאַחֲרִין וְלֹא מַקְדִּימִין.", "אם חל אחד מהן להיות בשבת, דוחין אותו למחר")],
 4: [("אֵין בֵּין", "ארבעה עשר וחמשה עשר של")],
 5: [("זְדוֹנוֹ בִּידֵי אָדָם", "שבת יש בה מיתת בית דין")],
 6: [("אֶלָּא דְּרִיסַת הָרֶגֶל", "שמודר הנאה אסור לו ליכנס בתוך שלו, ומודר מאכל מותר"),
     ("וְכֵלִים שֶׁאֵין עוֹשִׂין בָּהֶן אֹכֶל נֶפֶשׁ.", "שמותר להשאילן למודר מאכל"),
     ("אֵין בֵּין נְדָרִים", "האומר הרי עלי עולה"),
     ("לִנְדָבוֹת,", "האומר הרי זו עולה"),
     ("שֶׁהַנְּדָרִים חַיָּב בְּאַחֲרָיוּתָן,", "אם הפרישה ונאבדה")],
 7: [("שְׁתֵּי רְאִיּוֹת", "בין ביום אחד בין בשני ימים רצופים"),
     ("לְרוֹאֶה שָׁלשׁ,", "בין ביום אחד בין בשלושה ימים רצופים, או שתים ביום אחד ואחת למחר"),
     ("אֶלָּא קָרְבָּן.", "שהרואה שתים אינו טעון אותו"),
     ("מְצֹרָע מֻסְגָּר", "שטעון הסגר"),
     ("לִמְצֹרָע מֻחְלָט,", "שטמאו הכהן לגמרי")],
 8: [("בְּכָל לָשׁוֹן,", "בכתב של כל אומה ובלשון של כל אומה")],
 9: [("לִמְרֻבֶּה בְּגָדִים,", "כהנים ששמשו בבית שני, ואף בבית ראשון מן יאשיהו ואילך, שנגנזה צלוחית של שמן המשחה בימיו, ולא היו כהנים גדולים אלא בלבישת הבגדים בלבד"),
     ("פַּר הַבָּא עַל כָּל הַמִּצְוֹת.", "כהן משוח שהורה היתר בדבר שזדונו כרת, ועשה כהוראתו, מביא פר"),
     ("לְכֹהֵן שֶׁעָבַר,", "כהן גדול שאירע בו פסול ומינו אחר תחתיו, ועבר פסולו וחזר לעבודתו, והעבירו הבא תחתיו; הראשון קרוי משמש, והשני עבר"),
     ("וַעֲשִׂירִית הָאֵיפָה.", "חביתי כהן גדול שבכל יום; שאי אפשר להביא שתים")],
 10: [("בָּמָה גְּדוֹלָה", "במת צבור שהיתה בנוב וגבעון, בשעת היתר הבמות"),
      ("לְבָמָה קְטַנָּה,", "של כל יחיד ויחיד, שכל אחד היה עושה במה לעצמו")],
 11: [("בְּכָל הָרוֹאֶה,", "בכל מקום שיכול לראות משם את שילה"),
      ("יֵשׁ אַחֲרֶיהָ הֶתֵּר,", "כשחרבה שילה הותרו הבמות")],
}

# --- rows: which Mishnah lines (first,last; counted without the blank lines) stand beside which dibbur hamaschil of the Rav
ROWS = {
 1: [((0,3),[0]), ((4,5),[1]), ((6,8),[2])],
 2: [((0,10),[]), ((11,13),[0]), ((14,16),[]), ((17,20),[1])],
 3: [((0,2),[0]), ((3,3),[1]), ((4,4),[2,3,4]), ((5,5),[5]), ((6,7),[]), ((8,11),[])],
 4: [((0,1),[]), ((2,3),[0])],
 5: [((0,1),[0]), ((2,4),[1])],
 6: [((0,1),[0]), ((2,2),[1]), ((3,4),[2]), ((5,5),[3])],
 7: [((0,0),[0]), ((1,1),[1]), ((2,2),[2,3]), ((3,3),[4]), ((4,5),[])],
 8: [((0,1),[0]), ((2,2),[]), ((3,4),[1])],
 9: [((0,0),[0]), ((1,1),[1]), ((2,2),[2]), ((3,3),[3])],
 10: [((0,0),[0,1]), ((1,1),[2]), ((2,6),[])],
 11: [((0,1),[0]), ((2,3),[]), ((4,5),[1])],
}

# ===== פרק ב =====
DARK2 = {
 1: ["לא יצא", "הכי קאמר, עברי שקראה תרגום ואינו מבין בל' תרגום, או בכל שאר לשון שאינו מבין, לא יצא", "באותו לשון שהם מבינים"],
 2: ["שקרא מעט ושהא, וחזר וקרא מעט ושהא", "לצאת בקריאה זו", "שרש עשב שקורין לו סמא", "אבן שצובעים בה אדום", "מין שרף, ובלע''ז גומ''א",
     "ודריאול''ו בלע''ז, ובערבי זא''ג", "עשוי מעשבים ע''י דבק וכותבים עליו", "עור שלא נשלם תקונו. דמליח וקמיח ולא עפיץ על הספר. על הקלף"],
 3: ["שזמנו בי''ד", "שזמנו בט''ו"],
 4: ["שחייב אדם לקרות את המגילה בלילה ולחזור ולקראה ביום. וקריאה של יום לא תהא אלא לאחר הנץ החמה",
     "בי''א ימים שבין נדה לנדה. אם ראתה יום א' שומרת יום מחרתו וטובלת באותו יום עצמו משתנץ החמה"],
 5: ["פר כהן משיח, ופר העלם דבר של צבור, שמתודים עליהם חטאם שהביאום עליו", "ביערתי הקדש מן הבית", "וסמך את ידו על ראש העולה",
     "מגיש את המנחה תחלה בקרן מערבית דרומית של מזבח, ואח''כ קומץ", "בהקטרת קומץ קאמר", "קבלת הדם במזרק",
     "הזיית פרים הנשרפים וכל חטאות הפנימיות. וזריקת דם על המזבח נמי קרי הזייה"],
 6: ["מותרי תמיד של בין הערבים"],
}
GUF2 = {
 1: [("קְרָאָהּ תַּרְגּוּם,", "ואינו מבין בלשון תרגום"), ("בְּכָל לָשׁוֹן,", "שאינו מבין"), ("לַלּוֹעֲזוֹת בְּלַעַז.", "באותו לשון שהם מבינים")],
 2: [("קְרָאָהּ סֵרוּגִין,", "שקרא מעט ושהה, וחזר וקרא מעט ושהה"), ("אִם כִּוֵּן לִבּוֹ,", "לצאת בקריאה זו"),
     ("כְּתוּבָה בַּסַּם,", "שורש עשב שקורין לו סמא"), ("וּבַסִּקְרָא,", "אבן שצובעים בה אדום"), ("וּבַקּוֹמוֹס", "מין שרף"),
     ("וּבַקַנְקַנְתּוֹם,", "ודריאול״ו בלעז"), ("עַל הַנְּיָר", "עשוי מעשבים על ידי דבק וכותבים עליו"),
     ("וְעַל הַדִּפְתְּרָא,", "עור שלא נשלם תיקונו"), ("עַל הַסֵּפֶר", "על הקלף")],
 3: [("בֶּן עִיר", "שזמנו בארבעה עשר"), ("שֶׁהָלַךְ לִכְרַךְ", "שזמנו בחמשה עשר")],
 4: [("אֵין קוֹרִין אֶת הַמְּגִלָּה,", "קריאה של יום"),
     ("שׁוֹמֶרֶת יוֹם כְּנֶגֶד יוֹם", "באחד עשר ימים שבין נדה לנדה, אם ראתה יום אחד שומרת יום מחרתו וטובלת באותו יום עצמו")],
 5: [("וּלְוִדּוּי הַפָּרִים,", "פר כהן משיח ופר העלם דבר של צבור, שמתודים עליהם חטאם שהביאום עליו"),
     ("וּלְוִדּוּי הַמַּעֲשֵׂר,", "ביערתי הקודש מן הבית <small class=\"rf\">(דברים כו, יג)</small>"), ("לִסְמִיכָה,", "וסמך את ידו על ראש העולה <small class=\"rf\">(על פי ויקרא א, ד)</small>"),
     ("לְהַגָּשָׁה,", "מגיש את המנחה תחילה בקרן מערבית דרומית של מזבח, ואחר כך קומץ"), ("וּלְהַקְטָרָה,", "של קומץ"),
     ("וּלְקַבָּלָה,", "של הדם במזרק"), ("וּלְהַזָּיָה,", "של פרים הנשרפים וכל חטאות הפנימיות, וגם זריקת דם על המזבח נקראת הזיה")],
 6: [("וּלְהֶקְטֵר חֲלָבִים וְאֵבָרִים.", "מותרי תמיד של בין הערבים")],
}
DARK = {1: DARK, 2: DARK2}
GUF = {1: GUF, 2: GUF2}
PERAKIM = [1, 2]          # the perakim that are ready
NM = {}                   # number of mishnayos in each perek

def perek(path, n):
    s = io.open(path, encoding='utf8').read()
    idx = [m.start() for m in re.finditer('<h2>', s)] + [len(s)]
    return re.split(r'<h3>[^<]*</h3>', s[idx[n - 1]:idx[n]])[1:]

# ---------- Mishnah
mish_html = {}
mish_run = {}
def _mish(P, k, t):
    t = re.sub(u'לּ(?=[ :.,])', u'ל', t)   # a stray dagesh in a final lamed in the source text (כל הלילה, מגילה ב, ו)
    t = re.sub(r'\{[^}]*\}', '', re.sub(r'<[^>]+>', '', t)).strip()
    toks = t.split()
    mish_run[(P, k)] = re.sub(r' ([,.:])', r'\1', ' '.join(toks)).rstrip(':').rstrip().rstrip('.') + '.'
    if P != 1: return     # the line-by-line arrangement (earlier layout) exists only for perek 1
    starts = [b for b in BREAKS[k] if b != 'B']
    assert starts[0] == 0 and starts == sorted(starts) and starts[-1] < len(toks), k
    out, bi = [], 0
    seq = BREAKS[k]
    for n, b in enumerate(seq):
        if b == 'B':
            out.append('<div class="gap"></div>'); continue
        nxt = next((x for x in seq[n + 1:] if x != 'B'), len(toks))
        line = ' '.join(toks[b:nxt])
        line = re.sub(r' ([,.:])', r'\1', line)          # stray punctuation tokens
        if nxt == len(toks): line = line.rstrip(':').rstrip() + '.' if not line.rstrip(':').rstrip().endswith('.') else line.rstrip(':')
        out.append('<div class="ln">%s</div>' % line)
    mish_html[(P, k)] = out
for P in PERAKIM:
    ms = perek(MISH, P); NM[P] = len(ms)
    for k, t in enumerate(ms, 1): _mish(P, k, t)

# ---------- Bartenura
rav_html = {}
def _rav(P, k, t):
    t = t.replace(u'שהלד לכרר', u'שהלך לכרך')      # a clear typing error in the source text (מגילה ב, ג)
    t = t.replace(u'קודם ארבעה עשר, אך זכירה', u'קודם ארבעה עשר, אף זכירה')   # typing error in the Orayta text (מגילה ב, א); the second Otzaria text (Sivan22) has אף
    t = re.sub(r'\{[^}]*\}', '', t).strip()
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' ([,.:])', r'\1', t)
    segs = re.findall(r'<b>(.*?)</b>\.?\s*(.*?)(?=<b>|$)', t, flags=re.S)
    assert segs, k
    darks = list(DARK[P][k]); paras = []
    for dh, body in segs:
        body = body.strip().rstrip(':').strip()
        marked, pos = '', 0
        while darks:
            d = re.sub(r' ([,.:])', r'\1', re.sub(r'\s+', ' ', darks[0]))
            at = body.find(d, pos)
            if at < 0: break
            marked += '<span class="lt">%s</span>' % body[pos:at] if body[pos:at].strip() else body[pos:at]
            marked += '<span class="dk">%s</span>' % d
            pos = at + len(d); darks.pop(0)
        rest = body[pos:]
        marked += ('<span class="lt">%s</span>' % rest) if rest.strip() else rest
        if not body.endswith('.'): marked += '.'
        paras.append('<p class="rv"><b class="dh">%s.</b> %s</p>' % (dh.strip(), marked))
    assert not darks, (P, k, darks)
    rav_html[(P, k)] = paras
for P in PERAKIM:
    for k, t in enumerate(perek(RAV, P), 1): _rav(P, k, t)

CSS = '''
@font-face{font-family:"Keter YG";src:url("fonts/KeterYG-Bold.ttf") format("truetype");font-weight:700;font-display:swap}
@font-face{font-family:"Keter YG";src:url("fonts/KeterYG-Medium.ttf") format("truetype");font-weight:500;font-display:swap}
@font-face{font-family:"Frank Ruhl Libre";src:url("fonts/FrankRuhlLibre[wght].ttf") format("truetype");font-weight:300 900;font-display:swap}
@font-face{font-family:"David Libre";src:url("fonts/DavidLibre-Regular.ttf") format("truetype");font-weight:400;font-display:swap}
@font-face{font-family:"David Libre";src:url("fonts/DavidLibre-Bold.ttf") format("truetype");font-weight:700;font-display:swap}
:root{--bg:#fff;--fg:#111;--lt:#6f6f6f;--line:#bbb;--soft:#f4f1ea}
@media (prefers-color-scheme:dark){:root{--bg:#16150f;--fg:#f1ede3;--lt:#9a968c;--line:#444;--soft:#22201a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:"David Libre",serif;font-size:19px;line-height:1.6;direction:rtl}
main{max-width:1050px;margin:0 auto;padding:18px 16px 80px}
header{text-align:center;border-bottom:1px solid var(--fg);padding-bottom:12px;margin-bottom:10px}
header .bsd{font-size:13px;text-align:left;color:var(--lt)}
header h1{font-family:"Frank Ruhl Libre",serif;font-size:40px;margin:4px 0 0;font-weight:700}
header .sub{font-family:"Frank Ruhl Libre",serif;font-size:20px}
.legend{font-size:15px;color:var(--lt);text-align:center;margin:8px 0 22px}
.legend b{color:var(--fg)}
.m{border-top:3px double var(--line);padding:12px 0 2px;margin-top:14px}
.m h2{font-family:"Frank Ruhl Libre",serif;font-size:21px;margin:0 0 6px;font-weight:700}
.guf{margin:0 0 12px;text-align:justify;line-height:1.75}
.guf b{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:700;font-size:25px}
.guf .g{font-size:19px}
.rt{margin:0 0 12px;font-family:"Frank Ruhl Libre",serif;font-size:17px;letter-spacing:.06em;line-height:1.7;color:var(--fg)}
.rtl{font-size:12px;letter-spacing:0;color:var(--lt);border:1px solid var(--line);padding:0 6px;margin-left:6px}
.rtn{font-weight:700;border:1px solid var(--fg);padding:0 5px;letter-spacing:0;font-size:13px}
.pk{margin:0 0 8px;text-align:justify;line-height:1.7;font-size:18px}
.ps{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:500;font-size:20px;line-height:1.9}
.pl{font-weight:700;font-size:15px}
.pn{font-size:11px;color:var(--lt)}
.pk .src{font-size:12.5px;color:var(--lt)}
.prk{font-family:"Frank Ruhl Libre",serif;font-size:30px;text-align:center;margin:34px 0 4px;border-top:4px double var(--fg);padding-top:14px}
.pnav{text-align:center;font-family:"Frank Ruhl Libre",serif;font-size:16px;margin:6px 0}
.pnav a{color:inherit}
.x{border-top:3px double var(--line);padding:12px 0 2px;margin-top:14px}
.x h2{font-family:"Frank Ruhl Libre",serif;font-size:21px;margin:0 0 6px;font-weight:700}
.mam{text-align:center;font-family:"Frank Ruhl Libre",serif;font-size:21px;font-weight:700;margin:6px 0 12px}
.mam .src{font-weight:400;font-size:14px;color:var(--lt)}
.grid{display:grid;grid-template-columns:repeat(17,1fr);gap:4px;direction:rtl}
.grid .c{border:1px solid var(--fg);aspect-ratio:1;display:flex;align-items:flex-start;justify-content:flex-start;font-size:9px;color:var(--lt);padding:1px 2px}
.rav{border-top:1px solid var(--line);padding-top:8px}
.rav::before{content:"רבי עובדיה מברטנורא";display:block;font-family:"Frank Ruhl Libre",serif;font-size:13px;color:var(--lt);margin-bottom:4px}
.rv{margin:0 0 5px;text-align:justify;font-size:16.5px;line-height:1.5}
.dh{font-family:"Frank Ruhl Libre",serif;font-weight:700}
.dk{font-weight:700}
.lt{color:var(--lt)}
@page{size:A4;margin:15mm}
@media print{
 :root{--bg:#fff;--fg:#000;--lt:#4a4a4a;--line:#777}
 body{font-size:11pt;line-height:1.5}
 main{max-width:none;padding:0}
 header{padding-bottom:2mm;margin-bottom:1mm}
 header h1{font-size:24pt;margin:0}header .sub{font-size:13pt}
 .legend{font-size:9pt;margin:1.5mm 0 1mm}
 .m{padding:2mm 0 0;margin-top:3mm;border-top:1.5pt double var(--line)}
 .m h2{font-size:12pt;break-after:avoid;margin:0 0 1mm}
 .guf{line-height:1.6;margin-bottom:2mm;orphans:2;widows:2}
 .guf b{font-size:15pt}.guf .g{font-size:11.5pt}
 .rt{font-size:10.5pt;margin-bottom:2mm}.rtl{font-size:7.5pt}.rtn{font-size:8.5pt}
 .x{padding:2mm 0 0;margin-top:3mm;border-top:1.5pt double var(--line);break-inside:avoid}.x h2{font-size:12pt}.mam{font-size:14pt}.grid .c{font-size:6pt}
 .rav{column-count:2;column-gap:7mm;padding-top:1.5mm;border-top:.6pt solid var(--line)}
 .rav::before{display:none}
 .rv{font-size:9.8pt;line-height:1.4;margin-bottom:.8mm;orphans:2;widows:2}
}
'''
def guf(P, k):
    import unicodedata as U
    t, pos, out = U.normalize('NFC', mish_run[(P, k)]), 0, ''
    for anc, g in GUF[P][k]:
        anc = U.normalize('NFC', anc); at = t.find(anc, pos); assert at >= 0, (P, k, anc)
        end = at + len(anc); p = anc[-1] if anc[-1] in ',.' else ''
        out += '<b>%s</b>' % t[pos:end - len(p)]
        last = end >= len(t)
        out += ' <span class="g">– %s%s</span> ' % (g, '.' if (p == '.' or last) else ' –')
        pos = end
    if t[pos:].strip(): out += '<b>%s</b>' % t[pos:].strip()
    return out
def rt(P, k):
    # rashei teivos of the whole Mishnah, for chazara be'al peh: the first letter of every word, the Mishnah's own punctuation kept
    t = re.sub(u'[\u0591-\u05c7]', '', mish_run[(P, k)]).replace(u'\u05be', ' ')
    out = []
    for w in t.split():
        pre = '(' if w.startswith('(') else ''
        m = re.search(u'[\u05d0-\u05ea]', w)
        if not m: continue
        suf = ''.join(c for c in w[m.start():] if c in ',.)')
        out.append(pre + m.group(0) + suf)
    return ' '.join(out)
import json
PSK = json.load(io.open('pesukim.json', encoding='utf8'))    # made by pesukim.py from the Tanach text
def psk(P, k):
    out = ''
    for e in PSK:
        if e.get('p', 1) != P or e['m'] != k: continue
        vs = ' '.join(('<span class="pn">%s</span> ' % p if len(e['pss']) > 1 else '') + v for p, v in zip(e['pss'], e['verses']))
        out += '<span class="pe">%s<span class="ps">%s</span> <span class="src">(%s)</span></span> ' % (('<span class="pl">%s:</span> ' % e['label']) if e['label'] else '', vs, e['ref'])
    return out
PN = ['א', 'ב', 'ג', 'ד']
body = '<nav class="pnav">%s</nav>\n' % ' · '.join('<a href="#p%d">פרק %s</a>' % (P, PN[P - 1]) for P in PERAKIM)
for P in PERAKIM:
    R = range(1, NM[P] + 1)
    body += '<h2 class="prk" id="p%d">פרק %s</h2>\n' % (P, PN[P - 1])
    body += '<section class="x" id="p%d-psk">\n<h2>פסוקי הפרק</h2>\n%s</section>\n\n' % (P, ''.join('<p class="pk" data-m="%s"><span class="rtn">%s</span> %s</p>\n' % (HEB[k - 1], HEB[k - 1], psk(P, k)) for k in R if psk(P, k)))
    for k in R:
        # top: the Mishnah in one piece with the biur woven in, then its rashei teivos; beneath: the whole Rav, the explaining parts darker
        body += '<section class="m" id="p%d-m%d">\n<h2>משנה %s</h2>\n<p class="guf">%s</p>\n<p class="rt"><span class="rtl">ראשי תיבות</span> %s</p>\n<div class="rav">\n%s\n</div>\n</section>\n\n' % (P, k, HEB[k - 1], guf(P, k), rt(P, k), '\n'.join(rav_html[(P, k)]))
    body += '<section class="x" id="p%d-rtp">\n<h2>ראשי תיבות של כל הפרק</h2>\n<p class="rt all">%s</p>\n</section>\n\n' % (P, ' '.join('<span class="rtn">%s</span> %s' % (HEB[k - 1], rt(P, k)) for k in R))
# the chazara chart (its place is the end of the masechta): 101 boxes, under the ma'amar Chazal (Chagiga 9b, checked in the Gemara text)
body += '<section class="x" id="chz">\n<h2>חזרות</h2>\n<p class="mam">״אינו דומה שונה פרקו מאה פעמים לשונה פרקו מאה ואחד״ <span class="src">(חגיגה ט:)</span></p>\n<div class="grid">%s</div>\n</section>\n\n' % ''.join('<span class="c">%d</span>' % n for n in range(1, 102))
html = '''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>משנה בבהירות – מסכת מגילה</title>
<meta name="claude:search" content="משנה בבהירות, מסכת מגילה פרק א, במהלך החדש: המשנה לבדה באות כתר, מסודרת שורה שורה לפי העניין, ולצדה פירוש רבי עובדיה מברטנורא. החלקים בפירוש שמבארים את דברי המשנה עצמה כתובים באות כהה, והטעמים, המקורות והדינים שנוספו מן הגמרא באות בהירה.">
<style>%s</style></head><body><main>
<header><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">מסכת מגילה</div></header>
<p class="legend">למעלה המשנה עם ביאור משולב, מדברי רבי עובדיה מברטנורא. תחתיה פירושו במלואו: <b>באות כהה</b> – פירוש דברי המשנה עצמה, שממנו נלקח הביאור; באות בהירה – הטעמים, המקורות והדינים שנוספו מן הגמרא.</p>
%s
</main>
<script>try{var K="mishnah-rav-megillah-pos",y=+localStorage.getItem(K);if(y)scrollTo(0,y);addEventListener("scroll",function(){try{localStorage.setItem(K,scrollY)}catch(e){}},{passive:true})}catch(e){}</script>
</body></html>''' % (CSS, body)
io.open('index.html', 'w', encoding='utf8').write(html)
print('ok', len(html))
