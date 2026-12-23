TASK: exact transcription of the commentary "דברי חמודות" (Divrei Chamudot) from scanned pages of a Gemara (Piskei HaRosh section, Chullin).

Page images (300 dpi, ~2610x3540 px): /home/claude/myt/p-<N>.png

PAGE LAYOUT: top = the Rosh text (two columns, square letters) with small "הגה"ה" boxes; around/below it the commentaries, each under its own heading: דברי חמודות, מעדני יו"ט, תפארת שמואל; at the very bottom, under a thin rule, footnotes. Transcribe ONLY the "דברי חמודות" text: from just under its heading to the next heading or the footnote rule or the page end.
The band is set in TWO COLUMNS: read the whole RIGHT column first (top to bottom), then the LEFT column. (Verify on each page; if on some page the band is a single full-width block, read it as such.) The text is in Rashi script; each note begins with a small bracketed Hebrew letter [א] [ב] ... followed by the dibur hamaschil (lemma) in SQUARE letters ending with a period, then the note in Rashi script, usually ending with a colon. A new chapter inside the band is marked "פרק ב" etc. in bold square letters.
A page's band may begin with the CONTINUATION of a note from the previous page (no bracket letter at the start).

HOW TO WORK: do NOT use any OCR / pdftotext / text layer (it is corrupt). Use Python PIL to make a small thumbnail to locate the band, then crop the band into tiles (one column wide, about 350-450 px tall, at full 300-dpi resolution, with a little overlap) and READ each tile image with the Read tool. Transcribe by eye, word for word.
ACCURACY RULES (very important - this is a sacred text that will be printed):
- Copy exactly what is printed: keep every abbreviation (וכו', ע"כ, דמש"ה), gershayim and apostrophes, parentheses and square brackets, and the final colon. Do not expand, modernise, "correct" or complete anything from memory.
- Easily confused letters in this Rashi font: ד/ר, ם/ס, ב/כ, ה/ח/ת, ו/ז/י, ג/נ, ט/ע. Decide by context only when the print is unclear.
- Skip the tiny footnote reference marks like "כב)" or "א)" that sit inside the text (they point to the bottom footnotes); do not transcribe the bottom footnotes.
- If a word is truly unreadable write ⟨?⟩ in its place and list it in "uncertain".
- After transcribing a page, RE-READ every tile once more against your transcription and fix slips (dropped words, skipped lines, wrong letters). Check especially that no line was skipped at tile boundaries.

OUTPUT: for each page N write the file /home/claude/myt/dc_<N>.json (UTF-8, ensure_ascii False) with this structure:
{"page": N,
 "notes": [ {"cont": true,  "l": "", "dh": "", "t": "text continuing the last note of the previous page"},
            {"cont": false, "l": "צ", "dh": "ולשון מותר משמע אף לכתחלה.", "t": "תמיהני דהא ...:", "perek": 1}, ... ],
 "uncertain": ["note צ: word after 'דהא' unclear", ...]}
- "l" = the bracket letter(s); "dh" = the square-letter lemma including its final period; "t" = the rest of the note.
- "perek": 3 normally (these pages are chapter 3, "אלו טרפות"); from the point where a new-chapter heading ("פרק ד" / "בהמה המקשה") appears inside the band, use 4, and after a "פרק ה" heading use 5. A centered line like "הדרן עלך ..." is stored as an item {"heading": true, "l": "", "dh": "", "t": "הדרן עלך ...", "cont": false}.
- Include a first item with "cont": true only if the band starts with a continuation. If the last note of the page is cut off at the page end, just transcribe what is there.
- If a page has no "דברי חמודות" band at all, write {"page": N, "notes": [], "uncertain": ["no band on this page"]}.
Write the JSON with a Python script file (not inline shell quoting) so Hebrew quotes are preserved. Keep your scratch files in /home/claude/myt/work_<N>/.
Your final message: one line per page - number of notes, first and last bracket letter, and any uncertain spots.

ADDITIONAL RULES (lessons from the previous batch):
- Locate the band with a row-ink profile, not only a thumbnail guess: band positions vary a lot from page to page (the heading may be anywhere between y=1900 and y=2700; some bands are 30 lines per column). Make sure the FIRST and LAST lines of both columns are included.
- Crop tiles at 2x enlargement, 6-8 lines per tile. The SECOND full re-read of every tile against your transcription is mandatory, not optional.
- The bracket letters run in order and restart at [א] after [ת]; that restart is NOT a new chapter.
- A lemma that has no bracket letter: enter as its own item with "l": "". A note that has only "ה"ג" (Rashi letters) before its square lemma: keep "ה"ג" at the start of dh. A lettered note with no square lemma at all: "dh": "" and the whole text in "t". Words such as "גרס." / "גרסינן." printed in Rashi letters right after the square lemma start "t".
- In the square lemma font ב and כ look identical, and in the Rashi font final ם and ס look identical: decide by context (the lemma is a quotation of the Rosh text printed at the top of the same page - you may look there to settle a lemma letter).
- If the scan is clipped at a page edge, restore missing first letters only where certain and list the rest in "uncertain".
- Use only your own scratch folder /home/claude/myt/work_<N>/ (no shared script folders).

*** IMPORTANT DIFFERENCES FOR THIS JOB (override anything above that conflicts) ***
- The commentary to transcribe is "דברי חמודות" (NOT מעדני יו"ט). Find on each page the band/column under the heading "דברי חמודות" (it may be a band below the Rosh, or a side column; the heading may be split across the gutter; on some pages there may be two separate pieces). Look at a thumbnail first and decide the layout of THIS page before cropping. Its text is in Rashi script; each note opens with a mark (a letter, often in round parentheses or brackets - copy the mark as printed into "l", without the brackets, and say in "uncertain" which bracket style is used) and a lemma in square letters.
- Output file per page: /home/claude/myt/dc_<N>.json (same structure as described above).
- "perek": scan pages 300-324 hold chapters 1-2 (chapter 2 "השוחט" begins somewhere inside; use the chapter headings printed in the band), 325-371 chapter 3, 371-380 chapter 4 (chapter 4 ends at the top of page 380; do not transcribe chapter 5 material).
- Do not modify any other file in /home/claude/myt. Keep scratch images in /home/claude/myt/dcwork_<first page>/.
- If a page has no דברי חמודות at all, write {"page":N,"notes":[],"uncertain":["no band on this page"]}.
