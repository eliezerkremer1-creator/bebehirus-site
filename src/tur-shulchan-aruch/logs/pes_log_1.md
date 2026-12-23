# Pesukim – group 1 (OC 1–242) – log of non-obvious decisions

Tools: candidates rescanned with gershayim-aware extractor (tmp/g1/ext.py → tmp/g1/q.json). Applied with tmp/g1/apply2.py (same as apply.py, but keeps the Tur's own letters and punctuation and only adds nikud; maqaf added where the pasuk has it). Decisions: tmp/g1/decide.py + extra.py → dec.json.
Tool fix: pes.py clean_verse now turns &thinsp;/&nbsp; into spaces (before, paseq/setuma joined words and voc() emitted entities).

siman | quote | ref | why
---|---|---|---
32, 34, 36:51–53, 62, 66, 239 | שמע / קדש / והיה כי יביאך / והיה אם שמוע / ויאמר (parsha names) | דברים ו, ד / שמות יג, ב / שמות יג, יא / דברים יא, יג / במדבר טו, לז | names of the tefillin / Shema parshiyos = words of their first pasuk. "והיה כי יביאך" = the tefillin parsha 13:11 (not 13:5); Tur's spelling kept.
35 (all), 36:55–122 | single words / short phrases in column-start lists, tagin lists and the malei/chaser list | – | word lists for the scribe, not pasuk quotes. Left as is (the Tur's own spelling matters there)
29:8 | ימים | – | darshened word, but the pasuk has מִיָּמִים (other form). Not vocalized
51:25 | כי כל אלהי העמים אלילים / וה׳ שמים עשה | דברי הימים א טז, כו | in "הודו" (same words also Tehillim 96:5)
51:24 | הודו לה׳ קראו בשמו | דברי הימים א טז, ח | Pesukei d'Zimra (also Tehillim 105:1, Yeshayahu 12:4)
61:85–92 | pronunciation examples from Shema (בכל לבבך, על לבבכם, ואבדתם מהרה, וראיתם אותו, היום, והיו, ישראל…) | the Shema pesukim | vocalized, ref by the parsha of Shema meant
61:89 | ספרו בגוים / שבחי ירושלים / ותקם את / ויראו העם את | דה״א טז, כד / תהלים קמז, יב / נחמיה ט, ח / שמות יד, לא | Pesukei d'Zimra
64:13 | וכתבתם (x3) | – | the Tur's point is that you don't know which (דברים ו, ט or יא, כ). Left as is
89:13 | גויך (אל תקרי) | מלכים א יד, ט | the pasuk has גַוֶּךָ; Tur spelling kept
98:25 | לעמוד לשרת | דברים יח, ה | as in the existing @@ (exact words also in דה״ב ה, יד)
113:3 | הבו לה׳ כבוד שמו | תהלים כט, ב | per @@ (also 96:8)
113:46 | ואברהם היה יהיה | בראשית יח, יח | pasuk has הָיוֹ; Tur's "היה" kept → הָיֹה (manual)
37:4, 111:8–9, 236:11, 46:36 | ה׳ עליהם יחיו / ה׳ שפתי תפתח / ברוך ה׳ יום יום | ישעיה לח, טז / תהלים נא, יז / תהלים סח, כ | ה׳ stands for אדנ-י; vocalized by hand, ה׳ kept
118:17,19 | וכי יגור אתך גר | ויקרא יט, לג | (not שמות יב, מח), since it comes right after "מפני שיבה תקום"
131:27–28, 234:10 | ואנחנו לא נדע | דברי הימים ב כ, יב | the tefillah line is this pasuk (not שמות י, כו)
133:7 | ברכי נפשי | תהלים קד, א | the Rosh Chodesh mizmor (not 103)
133:14 | גדול ה׳ ומהולל מאד | תהלים מח, ב | Monday's shir shel yom
134:8 | רוממו ה׳ אלהינו | תהלים צט, ה | per @@ (also 99:9)
139:23 | דברי חכמים כדרבונות, וכמסמרות | קהלת יב, יא | Tur writes וכמסמרות with ס; vocalized by hand, letters kept
181:3, 26 | והתקדשתם / והייתם קדושים / כי קדוש אני / אני ה׳ אלהיכם | ויקרא יא, מד (added) | the words "כי קדוש אני" are only in 11:44; the existing @@ "ויקרא כ, ז" may be wrong, left for review
187:12 | נודה לך לעולם… | תהלים עט, יג | pasuk; "נודך"/"נודה לך" before it are nusach, left
199:14 | אב המון גוים נתתיך | בראשית יז, ה | –
220:6 | ויאמר העם אל שאול… | שמואל א יד, מה | Tur spells היהונתן/יהונתן (pasuk יוֹנָתָן); vocalized by hand with Tur's letters
236:7 | ה׳ ימלוך לעולם ועד | שמות טו, יח | –
211:12 | ארץ (x6) | דברים ח, ח (already there) | darshening the first and second "ארץ" of the pasuk
48:18, 46:87, 219:7 | pasuk in ׳…׳ inside a ״…״ quote | הושע יד, ג (added) / צפניה ג, כ / תהלים קז, לב | vocalized inside the ׳ ׳

Judged NOT pasuk (left): beracha names and nusach (שומע תפלה, יוצר אור, אשר יצר, רצה, מודים, עננו, אהבת עולם, יעלה ויבא, האל הקדוש, בונה ירושלים, תקע בשופר, אלהי אברהם…, פוקח עורים / זוקף כפופים / מתיר אסורים as berachos, עושה שלום במרומיו (Kaddish), ברוך שם כבוד מלכותו, מלך אוהב צדקה ומשפט, המוציא לחם מן הארץ, רוקע הארץ על המים, זכור רחמיך וחסדיך, והוא רחום in 134:4 (the tachanun), ברוך אתה ה׳ למדני חוקך in 47:16 (the Tur's point is that it isn't a chasima), האל הגדול הגבור והנורא as the beracha opening); Kaddish words; Gemara/Mishna quotes (עז כנמר…); single words that aren't from a specific pasuk (לכם in 242, כהנים, אמן, ציצית x3…).

Doubtful / left for review:
- 239:9 long bedtime-Shema nusach that strings many pesukim together (Zecharia 3:2 etc.) in one quote. Not vocalized (ref already there)
- 59:23, 125:4, 128:42, 131:19: nusach with a pasuk inside one quote. Not vocalized
- 94:8 "והתפללו אל העיר הזאת" and 102:14 "ועלי הכהן יושב על מזוזות היכל ה׳": the Tur quotes loosely; the ref is already there, no nikud added
- 46:9–10 "שכוי": a word explained from Iyov 38:36 (לַשֶּׂכְוִי). Not vocalized (the form is different)
- 24:24, 26 "ציצית": "שלש פעמים כתיב" covers several pesukim. Not vocalized ("לציצית" → במדבר טו, לט was)
