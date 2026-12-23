# Guide for writing Tur Yoreh Deah simanim (טור שולחן ערוך בבהירות)

Read STATUS.md (workflow) and look at finished examples first: data/087.txt, data/110.txt, data/124.txt, data/135.txt.
Work dir: /home/claude/tur/yd/src for show/by scripts; /home/claude/tur/yd for addsa/cmpx/saab.

## Per siman
1. `python3 ../scripts/show.py tur N N` (Tur text), `python3 ../scripts/show.py sa N N` (SA), BY refs:
   `python3 ../scripts/by.py N 2>/dev/null | python3 -c "import sys,re;t=sys.stdin.read();[print(m.group(),'|',t[max(0,m.start()-50):m.start()].replace('\n',' ')) for m in re.finditer(r'\([^)]{2,25}\)',t)]"`
2. Write data/NNN.txt (3 digits) in the DSL:
   - `#PAGE` / `#T קמ״א` (siman in gershayim) / optional `H1 הלכות …` when a new halacha starts (the Tur's own heading at the start of the siman; remove it from the text).
   - `#G ב` = bracket to SA seif ב; a seif that returns later: `#G ב 2`, `#G ב 3`. `#G -` = no SA seif.
   - `L text @@ ref` – one line per clause/inyan, punctuated (– ; : , ״ ״). ref only where it adds something: Gemara as `חולין צו ע״ב`, Rambam as `רמב״ם הלכות מאכלות אסורות פרק ט הלכה ד` (verify in rambam files with `python3 ../scripts/ram.py "<hilchos>" 'regex'` + awk for perek/halacha), pasuk `ויקרא יא, ט`, cross-ref `לעיל סימן צ״ב` / `לקמן סימן …`.
   - `B biur` – short explanation under the line, only where a reader needs it (hard word, the reasoning). Optional `|| source` only if verified (e.g. Rashi wording). No chiddushim, no other shitos, no halacha lema'aseh. No parentheses inside biurim.
3. Verify Gemara refs by searching the plain Bavli (run in src): `python3 ../scripts/f.py חולין 'phrase'` prints the daf of each match. If not verifiable, rely on the Beis Yosef's daf, or omit.
4. `cd /home/claude/tur/yd && scripts/addsa.sh N` then `python3 scripts/cmpx.py tur data N N` – read EVERY replace/insert/delete line. Only opened abbreviations allowed. Never "correct" the Tur: typos stay as printed and are logged. (Short replaces like «לומד»->«לומר» are real changes – revert them.)
5. `python3 scripts/saab.py data/NNN.txt` – open remaining abbreviations in SA text (words like X׳ → full word); foreign words (פשטיד״א etc.) stay; ה״ה inside source parentheses = הרב המגיד, keep closed.

## Conventions
- Open all abbreviations in the Tur text. א״א ז״ל → אדוני אבי הרא״ש ז״ל (ז״ל stays closed). ר״ת → רבינו תם, ר״י → רבינו יצחק, ר״ח → רבינו חננאל, ר׳ X → רבי X (also כר׳ → כרבי), ה״ר X stays, הר״ר stays, בה״ג → בעל הלכות גדולות, סה״ת → ספר התרומות, ת״ה → תורת הבית, ע״כ → עד כאן (or על כרחך by context), ס״א → `(נוסח אחר: …)`, יי״נ → יין נסך, כו״ם → עבודת כוכבים. Keep עכו״ם, עו״ג, א״י closed. Uncertain expansion → leave closed and log.
- Printer refs inside Tur text like "(נדרים נד:)" are moved to the @@ ref of that line.
- Printer glosses/hagahot inserted in the text that belong elsewhere: remove and log.
- Write "הרמב״ם" in running text.
- **Hilchos nidda and any siman dealing with marital intimacy (e.g. קפג–ר and similar later ones): write the Tur text split into lines with #G brackets and plain mar'eh mekomos, append SA – but NO biurim (no B lines) and no explanation of those matters.**

## Logging
Append Tur typos / doubtful readings / unopened abbreviations to YOUR OWN file `check_otzar_<first>-<last>.md` (not check_otzar.md), one line per item: `- קמ״א: ״…״ – כך בדפוס (צריך: …); נשאר.`

## Done = 
Every siman in your range has data/NNN.txt with Tur DSL + #SA block, cmpx clean except abbreviations, saab clean except foreign words. Final report: list of simanim done, any problems, and the path of your log file.
