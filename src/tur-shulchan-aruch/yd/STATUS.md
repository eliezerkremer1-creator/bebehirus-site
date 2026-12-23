# טור יורה דעה – מצב העבודה

Done: data/001.txt – data/075.txt (Tur DSL + SA appended via addsa.sh).

## Workflow per siman (run from /home/claude/tur/yd/src)
1. python3 ../scripts/show.py tur N N ; python3 ../scripts/by.py N 80 ; python3 ../scripts/show.py sa N N | grep '^(\|^[^(]' | cut -c1-150
2. Check refs: printf 'חולין|phrase\n' | python3 ../../scripts/chk.py   (Bavli plain files in yd/src symlinks)
   Rambam: python3 ../scripts/ram.py שחיטה 'regex'  or awk on rambam/<file>.txt (@@P perek, @@H halacha)
3. Write ../data/NNN.txt (3-digit). First siman of a halacha gets `H1 הלכות ...` after #T.
4. cd /home/claude/tur/yd && scripts/addsa.sh N   (appends #SA block; delete old #SA first if re-running)
5. python3 ../scripts/cmpx.py tur ../data N N  -> only abbreviation diffs allowed; Tur typos KEPT and logged in check_otzar.md
6. python3 ../scripts/saab.py ../data/NNN.txt -> open text abbreviations in SA (not source names in parentheses)

## Build (later)
flow4.py (fills pages) with cfg {"hil":"יורה דעה","simanim":...,"perseif":true,"files":[...]}; mafteach.py + front.py (mafteach at front, continuous numbering); cover email line (notes.md).
Volumes: split YD into parts like OC (~280-300 pages each).

## Notes
- User preference: strict religious boundaries – for hilchos nidda (קפג–ר) keep text and sources, no biurim.
- ר"ח opened as רבינו חננאל; ר"י as רבינו יצחק; ה״ר X kept; אדוני אבי for א"א.
- Done through 140 by me (Dec 9). Agents: 141-200, 201-265, 266-335, 336-403 (logs check_otzar_<range>.md; guide AGENT_GUIDE.md). cmpx: check ALL replace lines, not only long ones – short replaces hid real changes (לומד/לחוץ etc.). Keep Tur typos.
- ס״א in YD written "(נוסח אחר: …)". ה״ה inside SA source refs = הרב המגיד (keep closed ה״ה), not הוא הדין.
- Email page goes after cover (front2.py in OC: page 2), then mafteach.
- 141-200 done by agent (168.txt covers קסח–קסט; no 169.txt). Log check_otzar_141-200.md.
- 336-403 done by agent (hand SA fixes in 399, 403, 373 – don't rerun addsa). ר״ה→רשות הרבים bug in mksa: checked/fixed 001-140 (016, 130).
- מהל׳ bug fixed globally (SA refs → מהלכות).
- ALL 1-403 written (Dec 9). Logs merged into check_otzar.md. Next: build volumes.
- BUILT Dec 9: yd1 1-138 (261p), yd2 139-259 (274p), yd3 260-403 (259p). cfg tmp/cfg_yd{1,2,3}.json; /tmp/rbyd.sh; front3.py. 297: B note that SA has no כלאי בהמה.
