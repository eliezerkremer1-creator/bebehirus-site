# Every line of the Tur – its source, with the kind of source

The author's request: when learning the Tur he must know, for every sentence, WHAT he is reading – a Mishna, a Baraisa, the Gemara, a Rishon, or the Tur's own words – exactly as the Beis Yosef identifies it. Today most lines have no @@ and the reader cannot tell.

## Format (DSL)
`L <Tur text> @@ <ref>` – the @@ part is printed small in parentheses at the end of the line.

Ref wording:
- `@@ משנה, ברכות ב ע״א` · `@@ ברייתא, שבת יט ע״א` · `@@ גמרא, שבת יט ע״א` · `@@ ירושלמי, ברכות פרק א הלכה א` · `@@ תוספתא, ...` · `@@ מדרש ...`
- A Rishon / Gaon: `@@ רש״י שבת יט ע״א` · `@@ רי״ף ...` · `@@ רא״ש שבת פרק א סימן ...` · `@@ רמב״ם הלכות שבת פרק ל הלכה יג` · `@@ תוספות ...` · `@@ סמ״ג ...` · `@@ מרדכי ...` · `@@ הגהות מיימוניות ...` · `@@ בעל הלכות גדולות` etc. When the Tur names him in the line ("כתב הרא״ש"), give the exact place (or nothing if the BY gives no place) – never just repeat the name.
- Continuation of the same source on the next line(s): `@@ המשך הברייתא, שם` / `@@ המשך המשנה, שם` / `@@ המשך הגמרא, שם` / `@@ המשך דברי הרא״ש, שם`.
- A pasuk ref already there stays; join refs with `; ` (e.g. `@@ ברייתא, שבת יט ע״א; ישעיה נח, יג`).
- A line with NO @@ means: the Tur's own words (his psak, his summary, his connecting words). That is fine and intended.

## Splitting lines
If one line mixes sources – e.g. Baraisa words and then the Tur's own psak ("והלכה כמותו"), or the Gemara's words and Rashi's explanation woven in – split it into separate L lines at that point, each with its own @@ (or none for the Tur's own words). Only break lines: never change, add or drop a Tur word or punctuation mark (you may move a punctuation mark to the end of the new line). Keep the line inside the same #G block; B lines stay right under the line they explain.

Example (סימן רמ״ח):
```
L אין מפליגין בספינה פחות משלשה ימים קודם השבת. @@ ברייתא, שבת יט ע״א
L במה דברים אמורים? לדבר הרשות; אבל לדבר מצוה – מותר, ופוסק עמו שישבות. @@ המשך הברייתא, שם
L רבן שמעון בן גמליאל אומר: אין צריך לפסוק; @@ המשך הברייתא, שם
L והלכה כמותו.
L ודרך מועט, כמו מצור לצידון, @@ ברייתא, שם
L שלא היה ביניהם רק מהלך יום – @@ רש״י שם
L מותר אפילו בערב שבת. @@ ברייתא, שם
```

## How to find the source
1. The Beis Yosef on that siman: `cd /home/claude/tur && python3 scripts/by.py N 100000` – it goes "ומ״ש רבינו ... – משנה/ברייתא/מימרא בפרק ... (דף)". Follow it.
2. Confirm in the Gemara text: `src/plain_<מסכת>.txt` (search with python; strip nikud). Decide משנה vs ברייתא vs גמרא (מימרא/סוגיא) by what the Gemara itself shows (מתני׳ / תנו רבנן / תניא / אמר רב…). Give the daf as in our Gemara (the BY's daf is sometimes off – check).
3. Rambam: `/home/claude/tur/yd/src/rambam/<הלכות ...>.txt`; Rosh/Rif/Rashi on Shabbos etc. in src/ (shut_rosh.txt, ריף שבת.txt, רשי על שבת.txt, ran_shabbos.txt).
4. If the BY gives no source and you can't find one – leave the line without @@ (Tur's own words) only if it truly is his words; if it is clearly quoted from somewhere you cannot pin down, write the source as the BY names it without a daf. Never guess a daf.
5. Existing refs: check them; correct wrong ones; add the kind (משנה/ברייתא/גמרא) to bare dafs ("שבת יט ע״א" → "ברייתא, שבת יט ע״א").

## Limits
- Don't touch B lines' content, #G, #T, H1, #SA and below. Siman ר״מ (240) – only add plain refs, no splitting needed.
- Work only on your files. Write changes with a script; after each file verify: removing all " @@ …" parts and joining the L lines gives exactly the same Tur text as the backup `/tmp/bk3/<relative path>` (e.g. /tmp/bk3/data/oc/248.txt). Report any difference and fix it.
- Log non-obvious decisions (wrong daf in BY, couldn't find source, Tur's own words vs quote doubtful) to `/home/claude/tur/tmp/src_log_<group>.md`.
- At the end report: lines that got a source, lines split, refs corrected, doubtful places.
