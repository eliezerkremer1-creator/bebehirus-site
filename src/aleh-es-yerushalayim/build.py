#!/usr/bin/env python3
import sys, re
sys.path.insert(0, '/home/claude/aleh')
from conv import *

d0 = Doc('00_cover_intro_toc')
P0 = d0.paras()

def tx(i):
    return esc(d0.ptext(P0[i]).strip())

parts = []
A = parts.append

# ---------- title page (design of the previous kuntres) ----------
A(r'''\NoFolio\thispagestyle{empty}\SetKind{oldtitle}\mbox{}\clearpage
\NoFolio\thispagestyle{empty}\SetKind{blank}\mbox{}\clearpage
''')

# ---------- intro ----------
A(r'\Header{דברי פתיחה}')
A(r'{\centering\fontsize{9.5}{12}\selectfont\color{soft} %s\par}\vspace{3mm}' % tx(48))
intro = convert_maamar('00_cover_intro_toc', 50, 53, italic_box=False)
A(r'\begingroup\fontsize{10}{12.9}\selectfont'); A(intro); A(r'\par\endgroup')

# ---------- toc ----------
A(r'\clearpage\Header{תוכן הענינים}\vspace{2mm}\ShowToc\clearpage\Header{תוכן הענינים המפורט}\vspace{2mm}\ShowLongToc')

# ---------- part 1 ----------
A(r'\SectionCover{ענין א\'}{אעלה את ירושלים\\על ראש שמחתי}{}{מאמר בענין \textbf{אעלה את ירושלים על ראש שמחתי}}')
A(convert_maamar('al_rosh_simchati', 0, 33))
A(r'\SectionCover{ענין ב\'}{ציון היא דורש אין לה\\{\fontsize{15}{19}\selectfont מכלל דבעי דרישה}}{}{מאמר בענין \textbf{ציון היא דורש אין לה -- מכלל דבעי דרישה}}')
A(convert_maamar('al_rosh_simchati', 33, None))

A(r'\SectionCover{}{תפלת\\מעריב}{}{\textbf{תפלת מעריב}}')
A(r'\cleartoleft\OldPage{M0}\OldPage{M1}\OldPage{M2}\OldPage{M3}\OldPage{M4}\OldPage{M5}\OldPage{M6}\OldPage{M7}\OldPage{M8}\OldPage{M9}\OldPage{M10}')

A(r'\SectionCover{}{סדר התפלה\\לבקשת הגאולה}{}{\textbf{סדר התפלה לבקשת הגאולה השלימה}}')
A(r'\Header{סדר התפלה לבקשת הגאולה}')
A(convert_maamar('seder_geula', 0, 7))
A(r'\cleartoleft\OldPage{G0}\OldPage{G1}\OldPage{G2}')

A(r'\SectionCover{}{"הכוונה\\בשתיהן אחת"}{}{}')
A(r'\begin{SmallText}'); A(convert_maamar('hakavana', 0, 7)); A(r'\end{SmallText}')
A(convert_maamar('hakavana', 7, None).replace(r'\Byline', r'\AddToc{}{מאמר \textbf{"הכוונה בשתיהן אחת"} ממו"ח מרן המשגיח הגה"צ הרב מתתיהו חיים סלומון זצוק"ל}\Byline', 1))

# Shla
A(r'\SectionCover{}{תפלת\\השל"ה}{}{\textbf{תפלת השל"ה}}')
A(r'\cleartoleft\OldPage{s63}\OldPage{s64}\OldPage{s65}')

A(r'\SectionCover{}{סדר\\ברכת המזון}{}{\textbf{סדר ברכת המזון לשמחת נישואין}}')
A(r'\cleartoleft\OldPage{B0}\OldPage{B1}\OldPage{B2}\OldPage{B3}\OldPage{B4}')

# ---------- part 2 ----------
A(r'''\cleartoleft\NoFolio\thispagestyle{empty}\SetKind{oldtitle2}\mbox{}
\AddTocPart{קונטרס אעלה את ירושלים - חלק ב'}
\clearpage''')

A(r'\SectionCover{ענין א\'}{"ארץ חמדה"}{ענין א\'}{\textbf{"ארץ חמדה"} -- חשיבות ארץ ישראל גם בזמן הגלות}')
A(r'\begin{center}\Emblem\par\vspace{2mm}\TitleRule\end{center}\vspace{2mm}')
A(convert_maamar('eretz_chemda', 0, 17, epigraph=True))
A(convert_maamar('eretz_chemda', 17, 89))
A(convert_maamar('eretz_he', 0, None))
A(convert_maamar('eretz_chemda', 99, 166))
A(convert_maamar('repl_19_d', 0, 10))
A(convert_maamar('eretz_chemda', 172, None))

A(r'\SectionCover{ענין ב\'}{"שומרי מצותיו\\עוד ישובון לבצרון"}{ענין ב\'}{\textbf{"שומרי מצוותיו עוד ישובון לבצרון"} -- בענין היישוב החדש בארץ ישראל ובפרט בתקופה הזה}')
A(r'\begin{center}\Emblem\par\vspace{2mm}\TitleRule\end{center}\vspace{2mm}')
A(convert_maamar('shomrei', 0, 24, epigraph=True, skip_epihead=True))
A(convert_maamar('shomrei', 54, 57, label="ענין ב'"))
A(convert_maamar('shomrei', 24, 54))
A(convert_maamar('shomrei', 57, None))

A(r'\SectionCover{ענין ג\'}{"מהרו ועלו\\אל הארץ"}{ענין ג\'}{\textbf{"מהרו ועלו אל הארץ"} -- בענין העלייה לארצינו ובפרט בזמנינו}')
A(convert_maamar('maharu2', 0, None, ornament=False))
A(r'\SectionCover{ענין ד\'}{"נכספה וגם\\כלתה נפשי"}{ענין ד\'}{\textbf{"נכספה וגם כלתה נפשי"} -- הכיסופים לארץ ישראל ובית המקדש מחזירים אותם אלינו}')
A(convert_maamar('nichsefa', 0, None))


body = '\n\n'.join(parts).replace(' -- ', ' – ').replace("\\'", "'")
# Reb Moshe round 3 edits
# round 7
assert 'עכת"ד.ן}' in body
body = body.replace('עכת"ד.ן}', 'עכת"ד.}')
assert ') דן הן מצד' in body
body = body.replace(') דן הן מצד', ') שדן הן מצד')
assert 'עיין לעיל ענין א אות י שהארכנו' in body
body = body.replace('עיין לעיל ענין א אות י שהארכנו', 'עיין לעיל ענין א שהארכנו')

# round 5
body = body.replace('עם שאר גאוני עליון\\textsuperscript{4}', 'עם שאר גאוני עליון')
_add = convert_maamar('eretz_add98', 0, None).strip()
_k = body.index('\\textbf{שערי ירושלים נקראו אהובים')
_e = body.index('\\end{epibox}', _k)
body = body[:_k].rstrip() + '\n' + _add + '\n' + body[_e:]
_j = body.rindex('\\EpiSep', 0, body.index(_add[:40]))


assert '(הנאמר בחזרת הש״ץ ביום א׳ דר״ה)\\textsuperscript{5}' in body
body = body.replace('(הנאמר בחזרת הש״ץ ביום א׳ דר״ה)\\textsuperscript{5}', '(הנאמר בחזרת הש״ץ ביום א׳ דר״ה)')
body = body.replace('ולשלימות הדברים וכן לכבוד המועד דחנוכה שאנו חוגגים כעת ראוי', 'ולשלימות הדברים ראוי')
i = body.index('\\SubHead{[{בנין ירושלים ובית המקדש'); j = body.index('\\SubHead{{[מי שאינו מבקש')
body = body[:i] + body[j:]
k = body.index('לקבוע דירתו בארץ ישראל."]'); k = body.index('\n', k)
body = body[:k] + "\n\nועיין להלן ענין ד' שהארכנו עוד בענין זה." + body[k:]
# hakavana: Levush Mordechai quote in grey box
i=body.index('\\begin{IntroBlock}\nוא"כ מזה ילמוד'); j=body.index('\\end{IntroBlock}', i)+len('\\end{IntroBlock}')
body=body[:i]+'\\begin{quotebox}'+body[i:j]+'\\end{quotebox}'+body[j:]
# eretz chemda: the "אמנם" line belongs to the opening, before the ornament
m=re.search(r'\\StartOrnament\n\n\\SubHead\{\{(אמנם יש גם יחוס[^\n]*?)\}\}', body)
body=body[:m.start()]+'{\\bfseries\\fontsize{9.8}{12.6}\\selectfont '+m.group(1)+'\\par}\n\\StartOrnament'+body[m.end():]
# nispachim
body = body.replace('\\CSubHead{{כמה נספחים בענין הזה}}\n\n\\CSubHead{{נספח א}}\n\n\\CSubHead{{',
                    '\\NispachGroup{כמה נספחים בענין הזה}\n\\Nispach{none}{נספח א\'}{{', 1)
body = body.replace('\\CSubHead{{נספח}}\n\n\\CSubHead{{', '\\Nispach{left}{נספח}{{', 1)
body = re.sub(r"\\CSubHead\{\{(נספח [ב-ו]')\}\}\n\n\\CSubHead\{\{", lambda m: '\\Nispach{new}{' + m.group(1) + '}{{', body)

open('/home/claude/aleh/tex/body.tex', 'w').write(body)
open('/home/claude/aleh/tex/main.tex', 'w').write('\\input{preamble}\n\\begin{document}\n\\input{body}\n\\end{document}\n')
print('ok', len(body))
