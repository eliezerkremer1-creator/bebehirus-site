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

## NEW HAGAHA FORMAT (user, Berachos first)
For every place where the Rambam, the Rosh or the Tur clearly holds NOT like the Rif, write ONE hagaha with this structure:
  %{{רמב"ם הל' X פ"Y ה"Z}} "verbatim lashon" {{רא"ש פ"N סי' M}} "verbatim lashon" {{טור או"ח סי' K}} "verbatim lashon" {{ולהלכה – שו"ע או"ח סי' K סעי' L}} "verbatim lashon of SA and/or Rema"|
- Include only the rishonim among the three who differ from the Rif. Always end with {{ולהלכה – …}}, giving how the SA/Rema rule l'maaseh, verbatim; if they rule like the Rif, quote that.
- The part after `|` is EMPTY, because the sources are in the {{}} markers.
- If ONLY the SA/Rema rule differently (Rambam, Rosh and Tur do not argue), keep the existing SA/Rema-only hagaha as it is (old format).
- "Clearly not like the Rif" means a real difference in psak for a case the Rif speaks about, per REFINED HAGAHA TEST and YESH OMRIM RULE.
Sources:
- Rosh (פסקי הרא"ש ברכות): scratchpad/rosh_ber.txt, with <h2>פרק X</h2> headings.
- Tur OC: scratchpad/tur_oc.txt.
- Rambam: scratchpad/rmb_all.
- SA: scratchpad/sa_oc.txt etc. (scratchpad/sas.py 'סימן:סעיף').

## ALL RASHI (user)
Every Rashi on the Gemara that the Rif quotes must be there: every Rashi dibbur whose DH words appear in the Rif's text (from the matching daf) gets a <<DH|text>> note right after its last DH word. This is not a selection. It includes Rashi from other masechtos when the Rif quotes them.

## HAGAHA MARKER PLACEMENT (user, general rule)
The hagaha letter (א) must sit right after the specific word in the Rif that the posek disagrees with, not at the end of the line. Mark that spot with the character ‡ immediately after the word (after its Rashi note, if it has one): e.g. `בדיעבד הוא‡;`.
The `%` hagaha line must come directly after the Rif line that contains the ‡; move the `%` line up if it has to. The build replaces ‡ with the letter. Use exactly one ‡ per hagaha. Never put ‡ in a line that has no hagaha after it.

## BEIS YOSEF COMPLETENESS CHECK (user)
The user says no shita that argues with the Rif may be missing. For each din in the perek, open the Beis Yosef on the matching Tur siman (scratchpad/by.txt, structured by <h2>סימן X</h2>). Wherever the BY brings a rishon whose shita clearly differs from the Rif's psak, in a case the Rif speaks about, make sure the hagaha has it. Typical rishonim the BY brings: Rambam, Rosh, Tur, Rashba, Ran, Rabbeinu Yonah, Tosafos, Mordechai, Hagahos Maimoniyos, Raavad, Rabbeinu Tam, the Geonim.
- If a hagaha for that din already exists, add the rishon's lashon to it as another {{מקור}} "lashon" segment, placed before the {{ולהלכה – …}} part.
- If there is no hagaha yet, create one in the NEW FORMAT, with a ‡ placed after the disputed word.
Quote the BY's citation of that rishon verbatim, with the mareh makom as "{{רשב"א, הובא בב"י סי' X}}". Quote the rishon's own words directly only if you have his text: Rambam (rmb_all), Rosh (rosh_ber.txt), Tur (tur_oc.txt).

## SHABBOS NEW-RULES PASS (Nov 2026) — apply everything that was done for Berachos
Files: /home/claude/rif/shabbos/pN/rifN.txt (already: names ר' / א"ר / ר"ש etc. expanded by script; snapshot of the previous state in /home/claude/rif/shabbos_snap/). Work only in your own perakim; scratch files in /home/claude/rif/shabbos/pN/work2/. Make a backup copy rifN.before_pass.txt first.
Sources: Rashi /tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rashi_all/שבת.txt (and rashi_all/<other masechta>.txt when the Rif quotes another masechta); Gemara scratchpad/gemara_shabbos.txt; Rosh scratchpad/rosh_shabbos.txt (<h2>פרק X</h2>); Tur scratchpad/tur_oc.txt; BY scratchpad/by.txt; Rambam scratchpad/rmb_all/; SA scratchpad/sa_oc.txt etc. (scratchpad/sas.py 'סימן:סעיף' gives the full seif). Ready-made helper examples from Berachos: /home/claude/rif/p3/work_ar/cand.py (finds Rashi DH candidates in the Rif by daf) and ins.py.
Steps, in order:
1. ALL RASHI (see ALL RASHI rule above): every Rashi dibbur on the Gemara the Rif quotes whose DH words appear in the Rif (same sugya/daf) gets a <<DH|text>> note, verbatim. Keep existing notes. Never bring the same Rashi twice, and never the same comment from two masechtos.
2. Abbreviations still left in the Rif text (ר"א, ר"י, ר"ח, ר"ה, ר"פ, ב"ה, etc.): open the Gemara at that place and write the name out in full (רבי אליעזר / רבי אלעזר, רבי יהודה / רבי יוחנן, בית הלל …). If the Gemara doesn't settle it, leave it and list it.
3. Bold: only names of Tannaim and Amoraim, plus חכמים / רבנן / אחרים as speakers. Not תנו רבנן, ת"ר, תניא, תנא, תני, תני חדא, אידך. Add bold to any opening speaker name that is missing.
4. Hagahot: follow STRICT/REFINED test, YESH OMRIM rule, NEW HAGAHA FORMAT, BEIS YOSEF COMPLETENESS and HAGAHA MARKER PLACEMENT above, using the Shabbos sources. Convert existing hagahot to the new format where Rambam/Rosh/Tur differ; keep SA/Rema-only hagahot as they are; add every missing one; remove any that are not real disputes (list them). Every hagaha gets exactly one ‡ right after the disputed word.
   User-ruled NON-disputes (examples of what is not a hagaha): an added case/condition the Rif doesn't discuss; the Rif not ruling; a wider/narrower reading with no practical contradiction.
5. Do NOT change any word of the Rif except the name expansions. Verify at the end: strip markup and compare word-by-word with the snapshot in /home/claude/rif/shabbos_snap/rifN.pre_newrules.txt (allowed differences: name expansions only).
6. Verify every <<…>> text is a verbatim substring of the Rashi file and every quoted lashon is verbatim from its source.
7. Check that it builds: cd /home/claude/rif/shabbos/pN && HG_ORDER=<file containing {}> HG_INFO=/dev/null HG_HTMLONLY=work2/t.html RIF_TITLE=x python3 /home/claude/rif/p9/build2.py rifN.txt body.pdf — no traceback and no "PASUK NOT FOUND". Do not make PDFs; the layout is done separately.
Report (short): per perek — Rashi notes before/after, hagahot before/after (list each: posek + siman), names expanded/left, and a list "possible disputes / open questions" for the Rav.

## SHABBOS SECOND CHECK (Nov 2026) — independent review, the user insists NOTHING may be missing
You did not write these files; check them with fresh eyes. Files: /home/claude/rif/shabbos/pN/rifN.txt. First copy each to rifN.before_check2.txt. Scratch files in pN/work3/.
A. MISSING SHITOS. For every din in the Rif of the perek, open the Tur siman, the Beis Yosef on it (scratchpad/by.txt), the Rambam (rmb_all), the Rosh (rosh_shabbos.txt) and the SA/Rema seifim. List every rishon/posek whose shita differs from the Rif in a case the Rif speaks about (REFINED TEST + YESH OMRIM). For each, check that the hagaha has it; if missing, add it in the NEW FORMAT (verbatim lashon, {{מקור}}, ending {{ולהלכה – …}}), with ‡ after the disputed word. Also check each existing hagaha is a real dispute; if one clearly is not, remove it and list it.
B. RASHI. Check that every Rashi dibbur on the Gemara the Rif quotes, whose DH words are in the Rif (same sugya), has a <<DH|text>> note (verbatim, no duplicates, none from two masechtos). Add what is missing.
C. LINE DIVISION BY INYAN. Each line must be one unit of meaning (a statement / question / answer / quote / psak), with a blank line between stages of the sugya, as in /home/claude/rif/rif1.txt. Split lines that hold two units; join a unit that was broken in the middle for no reason. Only move line breaks — never change, add, drop or reorder words or markup. Keep @, #, %, {..}, <<..>>, ^^ attached exactly as they were (a % line must stay directly after the line with its ‡).
D. Verify: markup-stripped words identical to rifN.before_check2.txt except words you deliberately added inside notes/hagahot; every quote verbatim; HTML-only build passes (see step 7 of the SHABBOS NEW-RULES PASS).
Report (short): per perek — shitos added (posek + siman), hagahot removed, Rashi added, lines split/joined, and open questions for the Rav.

## ADDED-DIN HAGAHOT (user, Nov 2026 — general rule for all masechtos)
Besides real disputes, ALSO add a hagaha where a posek (SA, Rema, Rambam, Rosh, Tur, or a rishon brought in the Beis Yosef) ADDS A DIN to a din the Rif states: a new condition, limit, or case that the Rif's words do not say (e.g. Rif permits returning a pot; SA 253:2 adds "only if fully cooked and still hot"; Rif permits a breaking beam; SA 313:7 adds "והוא שיהיו רפויים"; Rema 334:22 adds "only במקום פסידא").
NOT for: a mere explanation/interpretation of the same words with no new din (e.g. "כל יוצאי יריכו" for "בריה ובר בריה" — stays out), and not where the Rif doesn't rule at all.
Format: exactly like the other hagahot — {{מקור}} "verbatim lashon" … ending {{ולהלכה – שו"ע …}} "verbatim" (or the old SA/Rema-only format if only the SA/Rema adds it). NEVER phrase it as a dispute: no "אבל", no "חולק על הרי"ף", no "(ובסתם פסק כרי"ף)" tails, no "X כרי"ף" remarks. Just bring the shitos and the halacha. ‡ right after the word the added din attaches to; the % line directly after that line.
For each perek: back up rifN.txt as rifN.before_added.txt; go din by din through the matching SA seifim (+Rema), Tur/BY, Rambam, Rosh; add every added-din hagaha; do not touch the Rif's words; verify verbatim quotes and the build (HTML-only) as before.
Report (short): per perek, the added hagahot (posek + siman, one line each) and anything borderline.

## HAGAHA RE-REVIEW (user, Nov 2026) — check every existing hagaha בעיון
The user found hagahot whose sources really say the SAME as the Rif (e.g. Berachos ch.3 tefillin in the cemetery: the BY 23 explains the Tur/SA "בבית הקברות" = within 4 amos, exactly like the Rif's "חוץ לד' אמות שרי" — removed). For EVERY hagaha in your perakim:
1. Read the Rif's line and its context, then each quoted source in full, and the Beis Yosef on that siman (how does the BY read the Rif and that posek?).
2. KEEP the hagaha only if at least one source (a) really rules differently from the Rif in a case the Rif speaks about, or (b) ADDS A DIN (a new condition/limit/case) to what the Rif says (ADDED-DIN rule). 
3. REMOVE a source segment that only repeats the Rif, or only explains the same words with no new din. If nothing is left but ולהלכה, remove the whole hagaha (and its ‡).
4. Never phrase as a dispute when it's an added din; remove any "אבל X כרי"ף" / "(ובסתם פסק כרי"ף)" style remarks the user doesn't want (keep a source that rules like the Rif only if it is the ולהלכה part).
5. Where a quoted lashon is much longer than the disputed point, you may cut it down to the part that carries the dispute/added din, but only as a verbatim contiguous excerpt.
6. Don't add new hagahot in this pass (that is a separate job). Don't touch Rif words. Keep ‡ correct (exactly one per remaining hagaha). Back up as rifN.before_review.txt first. Verify build (HTML-only) as before.
Report (short): per perek, each hagaha removed or trimmed, one line why (cite the BY where it decides).

## FULL BEIS YOSEF CHECK (user, Nov 2026 — Shabbos)
In Berachos the BY check only looked at BY passages that NAME the Rif. Now do it fully: for every din the Rif rules on in your perakim, read the WHOLE Beis Yosef (and Darkei Moshe if in the file) on the matching Tur siman/seif, not only lines that mention the Rif. If the BY brings a shita that rules differently from the Rif in a case the Rif speaks about (Rambam, Rosh, Tur, or a Rishon whose view the SA/Rema adopts as stam or yesh omrim) and there is no hagaha for it, ADD one in the NEW HAGAHA FORMAT, verbatim lashon, ‡ after the disputed word, ולהלכה from SA/Rema. (This overrides rule 6 of the re-review for this purpose only.) Added-din cases: don't add now, just list them in the report. Backups for Shabbos: shabbos/pN/rifN.before_review.txt. Sources: rosh_shabbos.txt, gemara_shabbos.txt, tur_oc.txt, by.txt, sa_*.txt, rmb_all/, rashi_all/ in the scratchpad. Build check: same HTML-only build as in the Shabbos passes (RIF_DIR=shabbos/pN).
