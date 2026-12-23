# Fixing scanning (OCR) errors in the Tur text – author approved

Our Tur text (from Otzaria) has OCR errors: look-alike letters swapped (ה/ח, ג/נ, ד/ר, ב/כ, ו/ז, ס/ם, ט/מ, ע/צ, ת/ה, ך/ן), e.g. הייב→חייב, כנון→כגון, דאובן→ראובן, יפסיר→יפסיד, ואטר→ואמר, כתכ→כתב, שנגה→שגגה, כרברי→כדברי, וחחנוני→וחננוני?(check). The author approved: FIX every word that is CERTAINLY a scanning error, and log each fix.

Do NOT change:
- genuine readings of the Tur, even if the BY says they are a ט״ס or another nusach (a different name of a Rishon, a different number, "מיל" vs "פרסה", missing/extra words);
- malei/chaser spelling (ו/י added or missing) or Aramaic/older spellings that are real words;
- anything where both the word and the alternative make sense in context. If in doubt, leave it and list it as doubtful.
A word is "certainly OCR" when as printed it is not a word (or nonsense in context) and swapping look-alike letter(s) gives the obvious intended word that fits the sentence (check context; check the BY's quotation of the Tur, or the Gemara, when unsure).

Input: your candidate file tmp/ocr_<N>.txt (format: word -> suggested (counts) | file:line | Tur line). Most candidates are FALSE positives (real words) – judge each in context. Also fix the same kind of error if you notice it elsewhere in the same line.
Edit only the Tur text of L lines (the part before " @@ "); the same word may also appear inside a B line quoting it – fix that too. Never touch #SA blocks, refs, or anything else. Other agents edit other words in parallel – edit with small in-place replacements (read-modify-write per file quickly), not whole-file rewrites from old copies.
Log every fix to tmp/ocr_log_<N>.md as: file:line | old → new | one-word reason; and a section "doubtful – left" with the ones you left.
After finishing, verify with a script: for each file you touched, compare against bak/before_ocr.tgz content (extract to /tmp/ocrbk_<N>) – the only differences must be your logged word replacements. Report briefly in English: number fixed, by volume (OC/YD/EH/CM), and doubtful count.
