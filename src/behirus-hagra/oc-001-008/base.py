import re, html, sys
O = 'מקורות/אוצריא/'
def rd(p): return open(O + p, encoding='utf8').read()

def daf(text, d):
    out, on = [], False
    for l in text.split('\n'):
        if l.startswith('<h2>'):
            on = (l == f'<h2>{d}</h2>'); continue
        if on: out.append(l)
    return out

def nk(s): return re.sub(r'[\u0591-\u05C7]', '', s)
def strip_tags(s): return re.sub(r'<[^>]+>', '', s).strip()

# --- Shulchan Aruch
sa = rd('הלכה/שולחן ערוך/שולחן ערוך, אורח חיים.txt')
s = sa.index('<h2>סימן רמב</h2>'); e = sa.index('<h2>סימן רמג</h2>')
sa242 = sa[s:e]
title = strip_tags(re.search(r'<b>(.*?)</b>', sa242).group(1))
body = sa242.split('<br>', 1)[1]
body = re.sub(r'<i [^>]*></i>', '', body)
main, rama = body.split('<small>')
main = strip_tags(main).replace('(א) ', '')
rama = strip_tags(rama)
assert rama.startswith('הגה')
rama = rama[3:].strip()

# --- Gra
gra = rd('הלכה/שולחן ערוך/מפרשים/ביאור הגרא/ביאור הגרא על שולחן ערוך אורח חיים.txt')
s = gra.index('<h2>סימן רמב</h2>'); e = gra.index('<h2>סימן רמג</h2>')
gl = [l for l in gra[s:e].split('\n') if l.startswith('<b>')]
gra_items = []
for l in gl:
    m = re.match(r'<b>(.*?)</b>\s*(.*)', l)
    gra_items.append((m.group(1), m.group(2)))
assert len(gra_items) == 5

# --- sources
B = 'תלמוד בבלי/סדר מועד/'
pes = daf(rd(B + 'פסחים.txt'), 'דף קיב.')
p_line = [l for l in pes if nk(l).startswith('תנא דבי אליהו')][0]
p_ybt = p_line[[m.start() for m in re.finditer(r'\S+',p_line) if nk(m.group()).startswith('כדתנן')][0]:]
shab = daf(rd(B + 'שבת.txt'), 'דף קיח.')
i = [k for k, l in enumerate(shab) if nk(l).startswith('והא דתנן: מי שיש')][0]
shab_q = shab[i] + ' ' + shab[i + 1]
assert 'עשה שבתך חול' in nk(shab_q)
yoma = daf(rd(B + 'יומא.txt'), 'דף עה:')
y_line = [l for l in yoma if 'וברדת הטל' in nk(l)][0]
tb = rd('תלמוד בבלי/ראשונים/תוספות/סדר מועד/תוספות על ביצה.txt').split('\n')
tb_line = [l for l in tb if l.startswith('לוו עלי ואני פורע')][0]
tp = daf(rd('תלמוד בבלי/ראשונים/תוספות/סדר מועד/תוספות על פסחים.txt'), 'דף ק:')
tp_line = [l for l in tp if l.startswith('שאין מביאין את השלחן')][0]
rosh = rd('תלמוד בבלי/ראשונים/ראש/סדר מועד/פסקי הראש על ראש השנה.txt')
a = rosh.index('ירושלמי בפ"ק דשבת הלכה א'); b = rosh.index('נזהרין:', a) + len('נזהרין:')
rosh_q = rosh[a:b]

def clean(s):
    s = strip_tags(s); s = re.sub(r'\s+', ' ', s); return s

def tos(line):
    d, rest = (line.split(' - ', 1) + [''])[:2] if ' - ' in line else line.split('. ', 1)
    return d, rest

sources = {
 0: [('גמרא פסחים קיב.', 'בביאור הגר"א נדפס "קי"ג א\'", ובדפוסים שלנו הוא בדף קיב.', None, clean(p_line)),
     ('גמרא שבת קיח.', None, None, clean(shab_q)),
     ('תוספות ביצה טו: ד"ה לוו עלי', 'הגר"א מגיה כאן: "וט"ס שם כשאין לו לפרוע וצ"ל כשאין לו ממי ללוות".', 'לוו עלי ואני פורע', clean(tb_line.split('ואני פורע.', 1)[1]))],
 1: [('גמרא פסחים קיב. (המשך הסוגיא הנ"ל)', None, None, clean(p_ybt))],
 2: [('פסקי הרא"ש, סוף מסכת ראש השנה (הירושלמי שהביא)', None, None, clean(rosh_q))],
 3: [('תוספות פסחים ק: ד"ה שאין מביאין את השלחן', 'דברי ה"יש מפרש" שמביא הגר"א הם בסוף הדיבור.', 'שאין מביאין את השלחן אא"כ קידש', clean(tp_line.split(' - ', 1)[1]))],
 4: [('גמרא יומא עה:', None, None, clean(y_line))],
}

