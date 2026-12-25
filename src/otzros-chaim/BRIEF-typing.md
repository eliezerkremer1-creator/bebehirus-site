# Typing a shaar of אוצרות חיים from the scan

You are typing part of a Hebrew sefer from a scanned print. It will be printed for a learning group, so accuracy is everything: never guess a word. If a letter is unclear, enlarge the crop (300–400 dpi); if still unclear, type your best reading and list it as a doubt. Everything is local files; no browser or computer-use is needed.

## The scan
`/home/claude/otzros/scan/otzros-chaim-36145.pdf` — ספר אוצרות חיים, Jerusalem print (תרס"ז), 120 pages, 400-dpi bitonal images. Each page has two columns (read the RIGHT column first, then the left). The main text is in Rashi script. At the bottom of the page, under the heading "איפה שלימה", are the notes of that commentary in smaller Rashi script, also in two columns (they may continue from page to page). PDF page 7 = דף א ע"א, 8 = א ע"ב, 9 = ב ע"א … (each PDF page is one amud). The running head of each page names the shaar and perek.
How to read: `pdftoppm -r 220 -f N -l N -png <pdf> /tmp/<yourdir>/p`, crop with Python PIL (one column, a band about 900x650 px, bands overlapping by a line or two) and view each crop with the Read tool. Use 300 dpi for the small notes and for anything unclear. Read every line; never skip a band.

## What to produce (file names are given in your task)
1. **text file** — the main text exactly as printed: the print's words, spelling and abbreviations (א"ק, בחי', נק', כנ"ל, ז"א …). Do not open abbreviations and do not correct the print, even where it looks wrong (list such places in the notes file). You add only light punctuation (commas, periods) and paragraph breaks (a blank line between paragraphs: at the print's own stops ":" or at a natural break). Conventions — follow the finished `/home/claude/otzros/akudim/text.txt` (read its first part before starting):
   - a perek heading is a line `@@H@@פרק ב` (for the first perek of a shaar too);
   - a centred line starts with `@@C@@`;
   - small-type glosses in the middle of the text: `@@S@@(…)@@/S@@`; glosses printed at body size stay in their own brackets as printed;
   - a diagram: a line `@@FIG@@` and describe it in the notes file;
   - leave OUT the note-reference letters/marks that stand in the main text (both the series that refers to איפה שלימה and the second series, e.g. מא) מב), that refers to the הגהות הרמ"ז kuntres).
2. **eifa file** — every איפה שלימה note that belongs to your part, exactly as printed (with its abbreviations), one note per paragraph, starting with its letter and its דיבור המתחיל as printed. Before each note put a line: `## אות X | פרק N | על המילים: "…"` giving the words of the main text where that note's reference letter stands (copy them exactly as you typed them in the text file; if the letter stands after other words than the note's own opening words, say so in brackets). The note letters restart in some perakim — record the perek carefully.
3. **notes file** (Hebrew) — (a) the PDF pages/columns you covered and where each perek begins; (b) every doubtful reading with its context and a saved crop name; (c) places where the print itself looks wrong; (d) anything not finished — say exactly how far you got. Do not claim more than you did.
Save crops that prove doubtful readings into an `img/` folder next to your files.

## Method
- Work in order and write the files as you go, so nothing is lost if you are interrupted.
- **Two passes are required.** After typing a perek, read your typed text against the scan a second time at 300 dpi, word by word, before going on. The first typing of the previous shaar had about 15 misreadings that only a second reading caught — mostly look-alike letters: ה/ד/ח, ו/י/ז, ר/ד, ם/ס, כ/ב/נ, and small words (הוא/היא, זה/זו, נ"ל/צ"ל). Read the notes twice too; where the print is faint, enlarge.
- Do not use any other edition or the internet to fill in words. The scan decides every word.

## Lessons from the earlier she'arim
- Look-alikes in this Rashi face: א/ח (א"ח = אחור is not א"א), צ/ל/נ (צ"ל, נ"ל, צ"ע, נ"ע), ד/ר, ס/ם at the end of an abbreviation (יש"ס), למעלה/למטה. Check each abbreviation letter by letter.
- The reference letter normally stands BEFORE the words the note opens with. In the `##` line always say in brackets whether the letter stands before or after the quoted words.
- In worn places a broken ו often looks like י (הוא/היא, זהו/זהי, הגבו'/הגבי'): decide by the sense and list only where the sense is open.
- Spelled-out names (יו"ד ה"י וי"ו ה"י, מילויים and rows of them in large square type): type letter by letter exactly as printed, check each letter at 600 dpi, and keep a row that the print sets apart as its own paragraph.
- The four-letter Shem, if printed in full, is typed exactly as printed; say so in the notes file.
- Never correct silently. A note's sub-paragraphs opening with an enlarged word: keep " : " before each, in one paragraph.
- A small line such as "בע"ח הוא פ"א משער…" above a perek: its own paragraph `@@S@@…@@/S@@`.

Your final message: pages covered, word count of the text file, number of notes, list of doubts, and anything not finished.
