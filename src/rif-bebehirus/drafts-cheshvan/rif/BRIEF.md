# רי"ף בבהירות — instructions for producing one perek

You produce ONE perek of the Rif as a print-ready booklet, exactly like the finished model:
- Model source: /home/claude/rif/rif1.txt  (Berachos perek 1 — READ IT FULLY FIRST; copy its conventions exactly)
- Model output: /home/claude/rif/rif_berachos_perek1.pdf
This is for a Rav and will be printed and learned. Accuracy is everything: never type a source from memory; every word of Rif, Rashi, posek, pasuk comes from the files below. If unsure, leave it out and list it in your report.

## Source files (all local, read-only)
- Rif text (Sefaria via Otzaria), one file per masechta: /tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rifall/ריף <מסכת>.txt  (`<h2>דף X.</h2>` = Rif amud; `(דף ב:)` inline = Gemara daf; strip `<i data-commentator…></i>` and `<sup…>*</sup>`)
- Rashi on Gemara, Berachos: scratchpad/rashi_ber.txt (`<h3>דף ב - א</h3>`, dibburim as `<b>DH</b>. text`). Other masechtos: fetch from Otzaria clone scratchpad/otz with `git -c core.quotePath=false ls-tree -r --name-only HEAD | grep "רשי"` then `git show "HEAD:<path>"` (repo is blobless; NEVER run git grep or ls-tree -l on the whole repo — too slow).
- Shulchan Aruch OC: scratchpad/sa_oc.txt (helper scratchpad/sas.py 'סימן:סעיף'); Tur OC: scratchpad/tur_oc.txt; Beis Yosef: scratchpad/by.txt; Rambam: scratchpad/rmb_*.txt (helper scratchpad/rmbh.py 'ספר:פרק:הלכה'). Other Rambam hilchos / SA YD/EH/CM: fetch from otz the same way.
- Printed Rif for nusach comparison (Berachos only): /mnt/user-data/attachments/ca32e932-7689-5742-a9d3-0581d001dc3a/28f757dd-Hebrewbooks_org_16102.pdf — Rif text is the large type at the top of each page; printed page N ≈ PDF page N+32; header shows the Rif daf (e.g. "ברכות יג.").  Read with the Read tool (pages param). Compare word by word and correct the Otzaria text to the print; list every change in your report. Where the print has an obvious misprint, keep the better reading and note it.

## Text format (rif<N>.txt) — same as rif1.txt
- One line per unit of meaning (statement / question / answer / quote), blank line between stages.
- `@X.` on its own line before the first line of a new Rif amud (X = Rif daf like `ח.` `ח:`).
- `#משנה:` / `#גמרא:` headings; `#הדרן עלך <name>` at the end.
- `**name**` bold for Tanna/Amora names that open a statement.
- `{דף ח:}` small Gemara-daf references exactly where the Rif has them.
- Pasuk: `[[ספר פרק,פסוק|plain words as the Rif quotes]]` — the build looks up nikud+teamim automatically (/home/claude/rif/pasuk.py). The plain words must match the pasuk; if build prints "PASUK NOT FOUND", fix the reference (Rif prints often have wrong refs — use the correct one and report it). Book names: תהלים, ישעיה, ירמיה, דברים, שמואל ב, מלכים א … (files in scratchpad/tn/; fetch missing books from otz OraytaToOtzaria/ספרים/לא ממויין/מקרא/...).
- Rashi note: `<<דיבור המתחיל|exact Rashi text>>` placed IMMEDIATELY after the last word of the DH in the Rif line (before punctuation/refs). Only Rashi from the Gemara, only on words that appear in the Rif, copied exactly (convert '' to "). Choose the dibburim that actually help (~1 per 3–4 lines, like the model).
- Ein Mishpat ref: `^^שו"ע <סימן> <סעיף> · רמב"ם <הלכות> <פרק>,<הלכה>` right after the line that states a halacha (after any Rashi note). Only refs you opened and verified say that din.
- Hagaha `%full exact lashon of the posek|exact mareh makom` on its own line right after the Rif line it disputes. ONLY where a posek (SA, Rema, Rambam, Tur…) really rules differently from the Rif. Not for mere additions or doubts. Quote the whole relevant lashon verbatim from the file.

## Build
```
cd /home/claude/rif/<your dir>
RIF_TITLE="רי״ף  <שם הפרק>  פרק <שני>  ברכות" python3 /home/claude/rif/build2.py rif<N>.txt body.pdf     (use U+2003 em-spaces between parts, like the default in build2.py)
RIF_MAS="מסכת ברכות" RIF_PRK="פרק <שני> · <שם>" python3 /home/claude/rif/covers.py
/home/claude/rif/assemble.sh . /home/claude/rif/<your dir>/rif_<masechta>_perek<N>.pdf
```
Run build2.py from your own directory (it writes body.html next to the output). Then render pages with pdftoppm and LOOK at every page: Rashi numbers right after the right word, hagahot on the same page as their letter, no broken bold, no "PASUK NOT FOUND".

## Final self-check before reporting (mandatory)
1. Diff the words of your rif<N>.txt (strip markup) against the Otzaria Rif text for the perek: the only differences allowed are your documented nusach corrections.
2. Every `<<…>>` Rashi text is a verbatim substring of the Rashi file.
3. Every `%` hagaha lashon is a verbatim substring of its source file.

## Report (short, Hebrew or English)
Output path, Rif dapim covered, list of nusach corrections, pasuk-ref corrections, hagahot added (posek + ref), anything uncertain.

## Masechtos other than Berachos (no printed copy available)
- Rashi for Shabbos: scratchpad/rashi_shabbos.txt (same format as rashi_ber.txt). Gemara text: scratchpad/gemara_shabbos.txt. Rambam Shabbos/Eruvin: scratchpad/rmb_שבת.txt, rmb_עירובין.txt. SA OC: scratchpad/sa_oc.txt. Tur OC: scratchpad/tur_oc.txt. Beis Yosef: scratchpad/by.txt.
- There is no print to compare. Keep the Otzaria Rif text; fix only clear typos that the Gemara text confirms (e.g. a non-word), and list every such fix. Do not "improve" readings.
- Do NOT run git commands yourself (other workers share the clone); everything you need is already in scratchpad. If a pasuk book is missing from scratchpad/tn/, leave that quote plain and report it.
- Booklet per perek. Title: RIF_TITLE="רי״ף  <שם הפרק>  פרק <מספר>  שבת" (em-spaces U+2003 between parts); RIF_MAS="מסכת שבת"; RIF_PRK="פרק <מספר> · <שם הפרק>". Run covers.py inside your own perek dir (it writes cover pdfs to the current dir).
NOTE: keep all helper/scratch files inside your own perek dir (e.g. /home/claude/rif/shabbos/pN/work). Do not use or create files directly in /home/claude/rif/shabbos/ — other workers share it.

## Eruvin / Pesachim
- Rashi: scratchpad/rashi_eruvin.txt, scratchpad/rashi_pesachim.txt (same format). Rambam Eruvin: scratchpad/rmb_עירובין.txt; Shabbos: rmb_שבת.txt. SA OC sa_oc.txt (simanim 345–416 eruvin/techumin). SA YD: scratchpad/sa_yd.txt.
- No printed Rif for these yet: keep Otzaria text, fix only clear typos confirmed by the Gemara, report them.
- Title/covers: masechta name "עירובין" / "מסכת עירובין" (or פסחים).

## FULL SOURCES NOW AVAILABLE (use them — the Rav requires nothing missing)
- Shulchan Aruch, all four chelakim: scratchpad/sa_oc.txt, sa_yd.txt, "sa_אבן העזר.txt", "sa_חושן משפט.txt".
- The whole Rambam (all 84 hilchos): scratchpad/rmb_all/<הלכות X>.txt (e.g. "rmb_all/הלכות דעות.txt").
- Rashi on every masechta of the Bavli: scratchpad/rashi_all/<מסכת>.txt (same format as rashi_ber.txt).
- REQUIREMENTS:
  1. Ein Mishpat: every din in the Rif gets its references in ALL relevant chelakim of SA and in the Rambam (whatever hilchos it belongs to), each opened and verified.
  2. Hagahot: EVERY place where SA, Rema or Rambam (any chelek / any hilchos) rules l'halacha differently from the Rif must have a hagaha — nothing may be missing. Search systematically: for each din, read the corresponding SA seif(im) and Rambam halacha(s) in full.
  3. Rashi: when the Rif quotes Gemara from another masechta, take Rashi from that masechta's file in rashi_all.

## BOLD NAMES RULE (confirmed by the user)
Bold (`**…**`) every Tanna/Amora name that OPENS a statement — the speaker: "**אמר רב יהודה**", "**א"ר זירא**", "**ר' מאיר אומר**", "**תנו רבנן**", "תניא, **ר' שמעון**", "ו**חכמים** אומרים", "כי אתא **רב דימי**", "**מר בר רב אשי** אמר", chains "**א"ר X אמר ר' Y**". Do NOT bold names merely mentioned inside a sentence ("כדרבי יוחנן", "מסייע ליה לרב", "הלכה כר' יהודה"). Go through the whole perek and make sure no opening name was missed.

## STRICT HAGAHA STANDARD (user feedback)
A hagaha only where the posek's PSAK yields a different practical halacha from the Rif's psak. NOT when the posek merely interprets the same Gemara more broadly/narrowly (e.g. SA "כל יוצאי יריכו" for Rif "הוא ובריה ובר בריה" — removed), not for qualifications, conditions the Rif doesn't discuss, or additions. When in doubt, use only an Ein Mishpat ref and list it in your report as "possible dispute" for the Rav to decide.

## REFINED HAGAHA TEST (supersedes the strict standard's wording where they differ)
The user worries real disputes are being dropped. The test is PRACTICAL: if someone does exactly what the Rif's words say, in a case the Rif's words actually cover, would he act differently from what SA / Rema / Rambam rules? If yes, it IS a hagaha, even when the posek's ruling comes from reading the same Gemara differently. Examples that ARE hagahot: Rabbeinu Tam's shkia (SA 261:2) vs the Rif's; Rambam's 2 amos vs the Rif's 4; SA "even hot" vs the Rif's "cold"; a Rema minhag that forbids what the Rif permits.
NOT hagahot:
- the posek adds a case or condition the Rif's words don't speak to;
- a wider or narrower reading that doesn't contradict anything the Rif says (e.g. 218:4 "כל יוצאי יריכו" vs "בריה ובר בריה" — removed at the user's request);
- the Rif only quotes the Mishnah or Gemara without ruling;
- a bare "יש אומרים" with no ruling.
Every case judged "not a hagaha" that is still close must be listed in the report under "possible disputes".
The user insists: NOTHING MAY BE MISSING. When you are in doubt and the practical outcome differs, include the hagaha.

## YESH OMRIM RULE (user, final)
If the SA or the Rema brings a "יש אומרים" (or "וי"א", "ויש מי שאומר", "יש חולקין", "יש מחמירין", "יש מקילין") that rules differently from the Rif in a case the Rif speaks about, it IS a hagaha. This holds even when the stam SA rules like the Rif. Quote the יש אומרים lashon verbatim. In the mareh makom you may note "(ובסתם פסק כרי"ף)".
Still NOT a hagaha: a different case or added condition that the Rif doesn't discuss, when there is no clear machlokes with the Rif's words.

## BOLD UPDATE (user)
Do NOT bold "תנו רבנן" / "ת"ר" / "תניא" / "תנא" / "תנ"ה". These are not names. Bold only names of Tannaim and Amoraim, plus "חכמים" (e.g. ו**חכמים** אומרים). In "תניא, **ר' שמעון**" bold only the name. The script /home/claude/rif/tools/unbold_tr.py does this.

## NO FULL HADRAN (user)
Do NOT include the full hadran prayer (the `&` lines) at the end of a masechta. Delete any `&` lines. Keep only the closing line "#הדרן עלך <perek> וסליקא לה מסכת <X>".
