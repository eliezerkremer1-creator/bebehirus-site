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

def perek1(path):
    s = io.open(path, encoding='utf8').read()
    i = s.find('<h2>'); j = s.find('<h2>', i + 5)
    return re.split(r'<h3>[^<]*</h3>', s[i:j])[1:]

# ---------- Mishnah
mish_html = {}
for k, t in enumerate(perek1(MISH), 1):
    t = re.sub(r'\{[^}]*\}', '', re.sub(r'<[^>]+>', '', t)).strip()
    toks = t.split()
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
    mish_html[k] = out

# ---------- Bartenura
rav_html = {}
for k, t in enumerate(perek1(RAV), 1):
    t = re.sub(r'\{[^}]*\}', '', t).strip()
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' ([,.:])', r'\1', t)
    segs = re.findall(r'<b>(.*?)</b>\.?\s*(.*?)(?=<b>|$)', t, flags=re.S)
    assert segs, k
    darks = list(DARK[k]); paras = []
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
    assert not darks, (k, darks)
    rav_html[k] = paras

CSS = '''
@font-face{font-family:"Keter YG";src:url("fonts/KeterYG-Bold.ttf") format("truetype");font-weight:700;font-display:swap}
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
.m{display:flow-root;border-top:3px double var(--line);padding:12px 0 2px;margin-top:12px}
.m h2{font-family:"Frank Ruhl Libre",serif;font-size:21px;margin:0 0 6px;font-weight:700}
.mish{float:right;width:fit-content;max-width:54%;margin:0 0 8px 24px;padding:2px 0 10px 22px;border-left:1px solid var(--line);border-bottom:1px solid var(--line);font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:700;font-size:25px;line-height:1.66}
.mish .ln{padding-right:1.1em;text-indent:-1.1em}
.mish .gap{height:.5em}
.rv{margin:0 0 6px;text-align:justify;font-size:17.5px;line-height:1.55}
.dh{font-family:"Frank Ruhl Libre",serif;font-weight:700}
.dk{font-weight:700}
.lt{color:var(--lt)}
@media screen and (max-width:640px){
 .mish{float:none;width:auto;max-width:none;margin:0 0 10px;padding:0 0 8px;border-left:0;font-size:23px}
 .rv{font-size:16.5px}
}
@page{size:A4;margin:15mm}
@media print{
 :root{--bg:#fff;--fg:#000;--lt:#4a4a4a;--line:#777}
 body{font-size:11pt;line-height:1.5}
 main{max-width:none;padding:0}
 header{padding-bottom:2mm;margin-bottom:1mm}
 header h1{font-size:24pt;margin:0}header .sub{font-size:13pt}
 .legend{font-size:9pt;margin:1.5mm 0 2mm}
 .cols{column-count:2;column-gap:9mm;column-rule:.6pt solid var(--line);column-fill:balance}
 .m{display:block;padding:0;margin:0 0 3.5mm;border-top:0}
 .m h2{font-size:12pt;break-after:avoid;margin:0 0 .8mm;border-bottom:1.2pt double var(--line);padding-bottom:.6mm}
 .mish{float:none;width:auto;max-width:none;margin:0 0 1.6mm;padding:0 0 1.4mm;border-left:0;border-bottom:.6pt solid var(--line);font-size:15pt;line-height:1.5;break-inside:avoid}
 .mish .gap{height:.32em}
 .rv{font-size:10.6pt;line-height:1.42;margin-bottom:1mm;orphans:2;widows:2}
}
'''
body = ''
for k in range(1, 12):
    # the Mishnah stays whole, in one block at the top right; the Rav flows beside it and on beneath it
    body += '<section class="m%s" id="m%d">\n<h2>משנה %s</h2>\n<div class="mish">\n%s\n</div>\n%s\n</section>\n\n' % ('' if k == 2 else ' keep', k, HEB[k - 1], '\n'.join(mish_html[k]), '\n'.join(rav_html[k]))
html = '''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>משנה בבהירות – מגילה פרק א (עם רע״ב)</title>
<meta name="claude:search" content="משנה בבהירות, מסכת מגילה פרק א, במהלך החדש: המשנה לבדה באות כתר, מסודרת שורה שורה לפי העניין, ולצדה פירוש רבי עובדיה מברטנורא. החלקים בפירוש שמבארים את דברי המשנה עצמה כתובים באות כהה, והטעמים, המקורות והדינים שנוספו מן הגמרא באות בהירה.">
<style>%s</style></head><body><main>
<header><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">מסכת מגילה · פרק א</div></header>
<p class="legend">המשנה בראש, ופירוש רבי עובדיה מברטנורא עמה. <b>באות כהה</b> – פירוש דברי המשנה עצמה. באות בהירה – הטעמים, המקורות והדינים שנוספו מן הגמרא.</p>
<div class="cols">
%s</div>
</main>
<script>try{var K="mishnah-rav-megillah-pos",y=+localStorage.getItem(K);if(y)scrollTo(0,y);addEventListener("scroll",function(){try{localStorage.setItem(K,scrollY)}catch(e){}},{passive:true})}catch(e){}</script>
</body></html>''' % (CSS, body)
io.open('index.html', 'w', encoding='utf8').write(html)
print('ok', len(html))
