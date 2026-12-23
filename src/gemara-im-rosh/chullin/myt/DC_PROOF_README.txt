TASK: PROOFREAD an existing transcription of the commentary "דברי חמודות" against the scanned page, and write a corrected file.

Read first /home/claude/myt/DC_README.txt - it describes the page layout, where the "דברי חמודות" band is, how to crop tiles, the accuracy rules and the JSON structure. (Ignore its OUTPUT file name; yours is below.)
For each of your pages N:
 - the scan is /home/claude/myt/p-<N>.png (300 dpi). The existing transcription is /home/claude/myt/dc_<N>.json.
 - Locate the band precisely (use a row-ink profile or a thumbnail; band positions differ per page; make sure you include its FIRST and LAST lines and both columns, right column first).
 - Crop the band into tiles at 2x enlargement (one column wide, about 6-8 text lines per tile, slight overlap) and READ every tile. Compare WORD BY WORD with the transcription: wrong letters (ד/ר, ם/ס, ב/כ, ה/ח/ת, ו/ז/י, ג/נ, ט/ע), dropped or added words, skipped or duplicated lines, wrong abbreviations/gershayim, wrong bracket letters, lemma (dh) boundaries, notes split or merged wrongly, missing first/last lines of the band.
 - Change the text ONLY where the print clearly differs. Do not "improve" the print: if the print itself has an odd word, keep it as printed. If the scan is cut at the page edge, restore the missing first letters only where certain; list the rest.
 - Keep the same JSON structure and item order (cont / l / dh / t / perek / heading keys as in the existing file).
OUTPUT for each page: /home/claude/myt/dcfix_<N>.json = the full corrected page (same structure), plus a key "changes": a list of strings "note <letter>: <old> -> <new>" for every change you made, and "uncertain": spots you still could not settle.
Write JSON through a Python script file kept in /home/claude/myt/dcproof_<N>/ (your own scratch folder; do not use shared folders). A convenient method: load dc_<N>.json in Python, apply your corrections as exact string replacements with an assert that each old string is found, then dump.
Final message: per page - number of changes, and the list of unresolved spots.
Extra rules for this batch: read every tile at 2x or more, and do a full word-by-word pass over every line of both columns (not only spot checks). Use the Rosh text at the top of the same page to settle ב/כ and ד/ר doubts in lemmas (a lemma is a quotation of the Rosh). Keep unlettered "ה"ג ..." items and heading items exactly as structured in the existing file. Keep ALL your scripts and scratch files only in /home/claude/myt/dcproof_<N>/ (no shared folders).

NOTE: the earlier transcriber listed doubtful spots in the "uncertain" list of each dc_<N>.json - look at each of them at high zoom and settle it if you can. NEVER overwrite fix_<N>.json files (they belong to another commentary); your outputs are dcfix_<N>.json only.
