# Brief: ספר החינוך בבהירות — one section, from the manuscripts

You are producing one section of Sefer HaChinuch for a printed edition (a bar-mitzvah gift tomorrow night). Accuracy of the nusach and of every source is the top priority. Work only inside /home/claude/chinuch. Do NOT edit arr_ber_nk.txt, tpl.html, the fonts, or publish anything. Write ONLY your own output files:
- `/home/claude/chinuch/parts/<YOURNAME>.txt` — the finished text in the markup below.
- `/home/claude/chinuch/parts/<YOURNAME>_notes.md` — short list of doubtful readings / sources you could not verify.
Make your own scratch folder `/home/claude/chinuch/work_<YOURNAME>/` for crops.

## 1. The text: Paris 400 is the base, word by word
- Print text (reading guide only, NOT the nusach): `clean_shemos.txt` (Shemos, numbered "נ. title" lines). For Vayikra take the Otzaria file: `cd /home/claude/Sivan22_otzaria-library && git -c core.quotepath=off ls-tree -r --name-only HEAD | grep "ספר החינוך"` then `git show "HEAD:<path>"`.
- Manuscript Paris BnF hebr. 400: image N full-res URL = `$(sed -n Np /home/claude/chinuch/ms/ids400.txt)/full/full/0/default.jpg` (curl -s -o fN.jpg). Two columns per page; the RIGHT column is read first. Crop with PIL into ~8 horizontal strips per column (right column x≈0.44–0.95 of width, left ≈0.04–0.56; adjust per page), resize to 1400px wide, and READ every strip with the Read tool. Shemos so far: Beshalach image 42, Yisro 43–54, Mishpatim starts 54 left bottom; mitzvah 49–51 on images 56–57, mitzvah 53 on image 58. Find your section by its opening words; it continues on later images.
- Second witness only where Paris is unclear or seems to skip: Casanatense 2857, `ms/ids.txt`, zoom with `$v/pct:x,y,w,h/full/0/default.jpg` (x,y,w,h must be INTEGERS).
- Where Paris differs from print in wording that matters, follow Paris and add a note `{{כן בכ"י פריז. ובדפוס: "..."}}`. Where Paris skipped words (scribe jumped between repeated words), fill from Casanatense/print with a note saying so. Where print has a sentence Paris lacks, leave it out and note `{{בדפוס נוסף כאן: "..." וליתא בכ"י פריז.}}`. Do not note trivial spelling (מלא/חסר, abbreviations).
- Open all scribal abbreviations (שנ' → שנאמר, ז"ל stays, בה"ה→ ברוך הוא as appropriate). Write the Shem as ה'.

## 2. ORDER — follow the manuscript
The manuscripts give each parsha's עשה mitzvos first, then the לא תעשה. Keep standard numbers (as in clean_shemos.txt). Output in manuscript order. Before the first lav of a parsha put the line `##מִצְוֹת לֹא תַעֲשֶׂה שֶׁבְּפָרָשַׁת X` (vocalized). A new parsha gets `##פָּרָשַׁת X` and then a `~` line with the parsha's count sentence (vocalized). The last mitzvah of a parsha is followed by `~נִשְׁלְמוּ מִצְוֹת פָּרָשַׁת X.`

## 3. Markup and layout (copy the style of /home/claude/chinuch/arr_ber_nk.txt — read its last 150 lines first!)
- `###מט. מִצְוַת דִּינֵי קְנָסוֹת` mitzvah heading (number in Hebrew letters + title, vocalized).
- One unit of meaning per line. Blank line between the stages: the mitzvah+pasuk / שורש / דינים / ונוהגת (and inside long שורש sections, between paragraphs of thought).
- First word of each stage bold: `**לְכַבֵּד**`, `**מִשָּׁרְשֵׁי**`, `**דִּינֵי**`, `**וְנוֹהֶגֶת**`.
- FULL NIKUD on every word of the Chinuch's own text (careful, correct Hebrew grammar).
- Pesukim: `[[exact words the Chinuch quotes, vocalized, maqaf kept|שמות כא, ח]]`. The build adds te'amim from the Tanach file, so the reference MUST be exactly right and the words must exist in that verse. Test every pasuk: `cd /home/claude/chinuch && python3 -c "from pasuk import with_teamim as w;print(w('...','שמות כא, ח'))"` — it must print the words WITH te'amim (None = wrong ref/words; fix it). Books available: בראשית שמות ויקרא במדבר דברים משלי תהלים ישעיה(one verse only). A phrase that is not literally a pasuk stays as plain text.
- Sources: `‹סנהדרין נב, ב›` right after the claim. Every Gemara/Mishna/Rambam/Midrash source must be FOUND in the actual text before you write it: `python3 find.py srcs/<file>.txt "phrase"` (shows daf). Bavli files: srcs/<masechta>.txt; if missing: `git -C /home/claude/Sivan22_otzaria-library show "HEAD:OraytaToOtzaria/ספרים/תלמוד בבלי/<masechta>.txt" > srcs/<masechta>.txt`. Other books: grep /tmp/tree.txt (`git -c core.quotepath=off ls-tree -r --name-only HEAD > /tmp/tree.txt` if absent). If you cannot find it, give NO source (list it in notes). Never guess a daf.
- Rule for דיני המצוה: do NOT source each listed din. Only after the Chinuch's own reference ("בפרק ז' מסנהדרין", "בבבא קמא פרק החובל", "במסכת X") add the daf range: `‹מט, ב – סח, א›` from `python3 perek.py srcs/<masechta>.txt`.
- `{{note}}` = variant note (Hebrew, short).
- Do not add explanations of your own.

## 4. Finish
Your .txt must contain only your section, starting with its first heading line. Then verify every `[[...|ref]]` with with_teamim (none may be None). Reply with: which mitzvos you did (numbers, in order), Paris image range, and the main variants/doubts (short, Hebrew OK).
