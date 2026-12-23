TASK: on scanned pages of "פסקי הרא"ש" (Rabbeinu Asher) on Masechet Berachos, locate every reference mark of "מעדני יום טוב" inside the Rosh text. The result places note marks in a printed sefer, so accuracy matters more than speed.

Scans (300 dpi): /home/claude/br/rc/R-NNN.png (NNN = 148, 149, ...; consecutive pages of the Rosh).

PAGE LAYOUT: a running header (e.g. "מאימתי פרק ראשון ברכות" between "רבינו" and "אשר"). The ROSH text is the upper block, in two columns (the RIGHT column is read first), in Rashi-type script; each siman opens with a large square letter (its number: א, ב, ג ...). Below it come separate blocks headed "דברי חמודות", "מעדני יום טוב", "תפארת שמואל" and small footnotes - do NOT transcribe those blocks.
Inside the Rosh text there are two kinds of small marks:
  - a letter in SQUARE BRACKETS, e.g. [א] [ב] ... [כ] [כא] ... - these are the Maadanei Yom Tov marks: record ALL of them, in reading order;
  - a letter in ROUND parentheses, e.g. (א) (ב) - Divrei Chamudot marks: ignore them (and leave them out of the copied words). Also ignore asterisks and other signs.

FOR EVERY [x] MARK record:
  "l": the letter(s) inside the brackets,
  "before": the 3 Rosh words immediately before the mark,
  "after": the 4 Rosh words immediately after the mark (the mark stands before the word it refers to),
  "siman": the number (large letter) of the siman of the Rosh in which the mark stands (a siman may continue from the previous page - then use the header/previous page to know it; if unsure say so in "note"),
  "col": "R" or "L".
Copy the Rosh words exactly as printed (abbreviations and gershayim as they are; use " and ' ); do not include other marks in the strings. Words in round parentheses that are part of the Rosh text (source references such as (דף כו.)) may be included as they stand. If a mark stands at the very beginning or end of the column/page, give the words that exist and say so in "note".

METHOD: do NOT use OCR / pdftotext. With Python PIL, find the Rosh block and crop each column into tiles at 2.5x-3x enlargement (5-7 lines per tile, small overlap, never clip a line's start or end) and READ every tile with the Read tool, line by line, so that no mark is skipped. The letters of the marks run in alphabetical order (א ב ג ... י יא ... כ כא ... ק קא ...) continuing from page to page within a perek: use this to notice a skipped mark, and go back to find it. Confirm the before/after words of each mark on a second, higher zoom (4x). Keep your scripts and scratch files only in /home/claude/br/rc/mwork_<N>/.

OUTPUT per page N: /home/claude/br/rc/mm_<N>.json = {"page": N, "header": "<the running header as printed, incl. perek>", "first_siman_on_page": "<siman in which the page's Rosh text begins>", "marks": [{"l": "א", "before": "...", "after": "...", "siman": "א", "col": "R", "note": ""}, ...], "uncertain": ["..."]}. A page with no marks gets "marks": []. Write the JSON with a Python script file (ensure_ascii=False).
Final message: per page - header, number of marks, first and last letter, any gaps in the letter sequence, and the uncertain spots.

ADDENDUM (learned on the first pages):
- The mark letters do NOT run יא, יב...: they run א ב ג ד ה ו ז ח ט י כ ל מ נ ס ע פ צ ק ר ש ת (22 single letters) and then start again at [א], several times within a perek; at the beginning of a new perek they restart at [א]. Judge "gaps" against this cycle. The print itself occasionally repeats a letter - record what is printed and note it.
- Add to every mark the key "perek": the number of the perek of the Rosh in which it stands (1-9; see the running header, e.g. "היה קורא פרק שני", and the perek headings / "הדרן עלך ..." inside the text - a page can contain the end of one perek and the start of the next).
- Bracketed words that are part of the Rosh text (variants such as [נ"א ...], [דף ח ע"ב]) are not marks.
