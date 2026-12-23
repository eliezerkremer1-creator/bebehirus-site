TASK: transcribe "עין משפט נר מצוה" from scanned Gemara pages (Talmud Bavli, Chullin, Vilna-type layout) and locate each of its reference marks inside the Gemara text. The result will be printed, so copy exactly; accuracy matters more than speed.

Scans (300 dpi): /home/claude/gm/p-NNN.png (3-digit, zero-padded; e.g. p-012.png = daf ב amud א, p-013.png = ב:, ... each file is one amud in order).

LAYOUT: the Gemara is the central block of large square letters, Rashi beside it on the inner side, Tosafot on the outer side. In the outer margins there are narrow columns with headings. The column headed "עין משפט / נר מצוה" (usually at the top of one of the margins; on some pages it continues lower or is short) is what you transcribe. Do NOT transcribe "מסורת הש"ס", "תורה אור", "גליון הש"ס", "רבינו גרשום", "הגהות הב"ח" or anything else.

Each Ein Mishpat entry starts with a bold serial mark (Hebrew letters, e.g. "כב", "כג", "א") followed by a small letter or letters (the Ner Mitzva numbering, e.g. "א", "ב", sometimes several letters such as "ב ג"), then the text, e.g.:
  כב א מיי' פ"ב מהלכות אבות הטומאה הלכה י טוש"ע י"ד סי' ג סעיף ח [וברב אלפס בגיטין פ"א דף קמו]:
Copy the whole entry exactly as printed - abbreviations, gershayim, square brackets and their contents, the final colon. Do not expand or correct anything. Entries often continue over several lines of the narrow column: join them into one string.

THE MARK IN THE GEMARA: the same bold serial mark (e.g. "כב") is printed small inside the Gemara text (the central block of large square letters) right before the word it refers to. For every entry, find its mark in the Gemara text of the same page and copy:
  "before": the 3 Gemara words immediately before the mark,
  "after": the 4 Gemara words immediately after the mark.
Copy the Gemara words exactly; leave out other marks (Mesoret HaShas letters, Torah Or marks, asterisks) from these strings. If a mark is not found on the same page, say so in "note" (do not guess). If one Gemara mark has two serial letters, or an entry has no mark, note it.

METHOD: do NOT use OCR / pdftotext (the text layer is corrupt). With Python PIL crop the Ein Mishpat column into tiles at 2.5x-3x enlargement (it is small type) and read them with the Read tool; crop the Gemara block into 2x tiles to find the marks (they are small; zoom further where needed). Keep all your scripts and scratch files only in /home/claude/gm/emwork_<N>/ (your own folders - no shared folders). After transcribing a page, re-read every Ein Mishpat tile against your text (mandatory) and fix slips.

OUTPUT per page N: /home/claude/gm/em_<N>.json = {"page": N, "entries": [{"mark": "כב", "text": "א מיי' פ\"ב מהלכות ... :", "before": "...", "after": "...", "note": ""}, ...], "uncertain": ["..."]}
 - "mark" = the bold serial mark only; "text" = everything after it (starting with the small Ner Mitzva letter(s)).
 - If a page has no Ein Mishpat entries, write "entries": [].
Write the JSON with a Python script file (ensure_ascii False).
Final message: per page - number of entries, first and last mark, how many marks were found in the Gemara, and the uncertain spots.
