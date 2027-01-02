# משנה בבהירות – מעבר מלא על הגוף (הוראות לבודק)

Work dir: /home/claude/mishnah-rav/moed . Each masechta: tools/data_<slug>.py holds
  DARK = {perek: {mishnah: [exact substrings of the Bartenura that are the source of the guf glosses, IN ORDER of the text]}}
  GUF  = {perek: {mishnah: [(anchor = exact unvocalized words of the Mishnah, gloss), ...] in order}}
The gloss is printed right after the anchor words inside the Mishnah. `cd tools && python3 build.py <slug>` rebuilds <slug>/index.html and must print "ok N".
Sources: src/<slug>_mish.txt, src/<slug>_rav.txt (Bartenura), src/<slug>_gem.txt (Gemara, when it exists) – use grep on the Gemara to check.
ONLY edit tools/data_<your slug>.py (first: cp it to review/<slug>.before.py). Do NOT git commit/push. Do not touch other masechtos or megillah.

## The job: read EVERY mishnah of your perakim, the guf against the whole Bartenura, both directions
`python3 tools/review/dump.py <slug> <perek>` prints, per mishnah, G: the Mishnah with {glosses}, R: the whole Bartenura with the dark (used) parts in [[ ]].
(dump2.py shows only the unused text, long stretches cut – use dump.py when unsure.)
1. NOTHING MAY BE MISSING (most important – more important than removing): wherever the Rav explains a WORD or the plain meaning/metzius/kesher of the Mishnah's own words and it is not in the guf – add it (tuple in GUF at the right place in order + the exact Rav substring in DARK in text order).
2. Remove from the guf (it stays below in the Rav; delete tuple from GUF and its string from DARK) only what is clear:
   - "why the Mishnah says it": a ta'am the Rav adds when the Mishnah's words are understood without it (שהרי, מפני ש, גזירה שמא, דכתיב). EXCEPT when the Mishnah itself gives a reason/argument – then the Rav's explanation of that reason stays, whole.
   - GEDER or SHIUR of the din taken from the Gemara when the Mishnah's word itself is understood: "אפילו…", "ובלבד…", "דוקא…", "לאו דוקא", "וכמה…", an ukimta ("כגון ש…" that limits the case), "והוא הדין", even when the Gemara asks "מאי"/"וכמה". Examples removed by the author: "אפילו בסעודה קטנה", "בקולמוסו – התחוב אחורי אזניו כדרך הסופרים" (= אומן דרך אומנתו, שבת יא:), "ובית הלל מתירין – כדי שיצא מפתח ביתו", "שיצולו – כמאכל בן דרוסאי", "ברובן – שתהא שלהבת עולה מאליה", "החולה – חולה שיש בו סכנה".
   - reconciling two mishnayos (דהא תנן… אלא), "להכי תנא / לאשמועינן / לומר לך", "והכי קאמר" when the Mishnah is understood without it; details of a story the Mishnah only alludes to when the words are understood.
3. STAYS in the guf: the meaning of a word that is not understood by itself (incl. la'az/Targum/origin of a name), what a thing is and how it is normally done (metzius that clarifies the word, not a din), who/what a word refers to, kesher to the previous mishnah, both pirushim when the Rav gives two (אי נמי), sealed language not understood without the biur (e.g. "שתים שהן ארבע") even if it comes from the Gemara, names of things/crafts not understood without explanation.
4. When it is not clear whether the Rav explains the word or gives a geder – OPEN THE GEMARA (src/<slug>_gem.txt) and decide by what it shows, not by the Rav's wording alone. If still in doubt: KEEP it in the guf and list it under "ספקות".
5. Biur meshulav: a gloss never repeats the Mishnah's own words, and comes right after the word it explains (shorten the anchor so it ends at that word: "ולא יקרא – בספר – לאור הנר", not after the whole phrase). Fix these. A gloss may be adapted wording of the Rav; DARK must be exact substrings.
6. Pitfalls: if the same anchor words occur twice in a mishnah, removing the first tuple makes the second gloss jump to the first place – lengthen the anchor so it is unique/right. After edits always run build.py and re-dump the mishnah to see the result. Keep valid Python (no "[," or ", ]").
Helpers (optional): `python3 tools/review/rmsub.py <slug> '[[perek,mishnah,"substring of the gloss"],...]'` removes those glosses (+their DARK when it can match; it prints "DARK no match" when you must remove the DARK string yourself with `python3 tools/review/darkrm.py <slug> '[[p,m,"substring of dark string"]]'`). Run helpers from tools/ . Or edit the file directly.

## Report: write review/<slug>.md in Hebrew
For every change: פרק, משנה – what was removed / shortened / added / moved (old → new wording, Mishnah words then "–" gloss). Then "ספקות שנשארו בגוף" (short list with a one-line reason; say when you checked the Gemara and what it shows). Then one line: which perakim were fully read. Be accurate: only claim what you actually read and did.
