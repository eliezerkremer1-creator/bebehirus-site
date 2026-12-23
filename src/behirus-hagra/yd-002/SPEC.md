# בהירות הגר"א – יורה דעה סימן ב' – הוראות עבודה לחלק שלך

You are preparing data for one part of Shulchan Aruch Yoreh De'ah siman ב for the sefer "בהירות הגר"א".
The finished siman ב must be built exactly like siman א (see /home/claude/yd1/d1.py … d14.py and s1*.py … s12.py as worked examples – READ two or three of them first, e.g. d1.py, d2.py, d5.py, s2.py, s12.py).

## Inputs
- Shulchan Aruch + Be'er HaGolah (BHG) items: `cd /home/claude/yd2 && python3 -c "from bhgyd import bhg, seifim; ..."` – `seifim('ב')`, `bhg('ב')` (letters, the SA words, the BHG text).
- Biur HaGra on siman ב: /root/yd/gra.txt, section `<h2>סימן ב</h2>` (items (א)…(כז), with `<br>(ליקוט)` additions).
- Source texts: /root/yd/s/*.txt (chul.txt = Gemara Chullin, NOT vocalized; az, bm, san, ket, kid, yev, … = vocalized Bavli; t_*.txt Tosafot; r_*.txt Rashi; rosh_chul, ran_chul, rif_chul, rmb_sh (Rambam hilchot shechita, vocalized), tur.txt, by.txt, taz.txt, shach.txt, th.txt (Torat HaBayit), bedek.txt (Bedek HaBayit), dm.txt (Darchei Moshe), sa_cm.txt …), /root/yd/x and /root/yd/x2 (Tosefta Chullin, Rashba responsa vol 1, etc.).
- More books: the Otzaria git repo at /root/otzaria-library. List: `cd /root/otzaria-library && git -c core.quotePath=false ls-tree -r --name-only HEAD | grep <title>`; read: `git -c core.quotePath=false show "HEAD:<path>" > /home/claude/yd2/src/<name>.txt`. Vocalized Bavli for most masechtot is under `OnYourWayToOtzaria/.../גמרא/` or `extraBooks/SefariaToOtzria/...` – check; Chullin is NOT vocalized anywhere, so you vocalize it by hand.
- Helpers: `from common import *` (in /home/claude/yd2) gives `grab(file, start, end)` (nikud-insensitive, file name relative to /root/yd/s/ or absolute) and `V(vocalized, original, key)` – V checks your vocalized text equals the original letter for letter (only nikud added) and records mismatches in `BAD`.

## Rules (from the author – follow strictly)
1. Gra text word for word, all abbreviations opened (כו' → וכולי, ע"ש → עיין שם, ס"ק → סעיף קטן, ד"ה → דיבור המתחיל, ע"ב → עמוד ב', ש"ס etc.). When unsure what an abbreviation stands for, look it up; if still unsure, leave it and list it in your report. Names of seforim/people written out (תוס' → תוספות, ר"י → find who; ת"ה → תורת הבית; בד"ה → בדק הבית; מה"ב → משמרת הבית; ב"י → בית יוסף; הג"ה → הגה). Keep "(ליקוט)" at the start of a ליקוט dibbur and "(עד כאן)" for (ע"כ). Keep parentheses/brackets of the print.
2. Gra format: list GRA = [('#', "סעיף א'"), ('<dibbur hamatchil, ending with .>', '<text>'), ...]. Short quotations the Gra makes from a source go in ⟨…⟩. Put a source key `{key}` right after the mention of each source. A source cited twice gets the same key again.
3. EVERY source the Gra or the BHG cites is quoted in full, vocalized (nikud), with an exact title ("גמרא חולין דף ג:", "תוספות חולין דף ג. דיבור המתחיל "…"", "רמב"ם הלכות שחיטה פרק ד' הלכה י"א", …). Quote the whole relevant passage – enough for the halacha and the source's own context; "[...]" only for parts not needed. Quote EXACTLY as in the text file (V() must pass). Abbreviations inside sources stay as printed.
4. No doubles: a source quoted once is not quoted again – later mentions get an entry with empty text and a note pointing to where it was quoted (e.g. `('גמרא חולין דף ד.', 'לעיל במקורות הבאר הגולה, אות ג\'.', None, '')` or `'לעיל במקורות הגר"א, סעיף ב\'.'`). The BHG comes before the Gra on the page, so when the BHG and the Gra cite the same passage, the full text goes in the BHG list and the Gra entry is a reference to the BHG letter.
5. A source is brought if it adds anything at all (even one word / different wording) beyond what is already printed. Only an identical text is skipped.
6. BHG data: BN = { seif_index (0-based): [ (letter, title, note, text), ... ] } – the first source of a letter carries the letter, further sources of the same letter have letter ''. Same as siman א's BN lists.
7. If a sefer is not available to you, do NOT invent text: write the entry with note "…אינו לפנינו" and, if the Beit Yosef or another available sefer quotes it, quote that instead and say so in the note. List every missing sefer (exact name and place) in your report.
8. Vocalize carefully and grammatically (Aramaic too). Don't change a letter. Double-check V() reports nothing.

## Output (only in /home/claude/yd2, only your own files)
- `s<part>.py`: the source texts (orig grabs + V(...) vocalized), like /home/claude/yd1/s2.py.
- `d<part>.py`: `from s<part> import *`, then `GRA` (list, starting with the '#' seif marker(s) of your seifim), `BN` (dict, your seifim only), `GN` (dict key → (title, note, None, text)). Prefix ALL your keys with your part letter (e.g. `a_g13a`) so they don't clash with other parts.
- Running `cd /home/claude/yd2 && python3 -c "import d<part>; import common; print(common.BAD)"` must print `[]`.
- A short report (your final message): list of sources you quoted, abbreviations you were unsure of, missing sefarim, anything doubtful.
