# Checking the biurim of "טור שולחן ערוך בבהירות" – Orach Chaim

You check the short biurim (B lines) in a list of data files. Work in Hebrew sources; write in Hebrew.

## File format (DSL)
- `L text @@ ref` = a line of the Tur (DON'T change the Tur words or the @@ refs).
- `B biur || source` = a short biur under the line above it. `|| source` is optional, e.g. `|| בית יוסף`, `|| בית יוסף בשם הרא״ש`, `|| ב״ח`, `|| רש״י ברכות יג ע״א`, `|| משנה ברורה`.
- `#G`, `#T`, `H1`, `#PAGE`, and everything from `#SA` on – don't touch.

## Sources (all local)
- Beis Yosef for siman N: `cd /home/claude/tur && python3 scripts/by.py N 100000` (prints the whole siman, split by its own paragraphs). Raw file: `src/בית יוסף.txt`.
- Also: `src/בח.txt`, `src/דרישה.txt`, `src/פרישה.txt`, `src/דרכי משה.txt`, `src/משנה ברורה.txt`, `src/רשי על שבת.txt`, `src/ran_shabbos.txt`, Gemara `src/plain_<masechet>.txt` / `src/bavli_*.txt`. Search with grep/python (strip nikud with re.sub('[֑-ׇ]','',t)).

## What to do, for every B line in your files
1. Find what the biur rests on, first in the Beis Yosef of that siman, then Bach / Prisha / Derisha / Darkei Moshe, Rashi or Ran on the Gemara, Mishna Berura.
2. If the biur matches the source – make sure it ends with `|| <source>` (the most specific: "בית יוסף", "בית יוסף בשם הרשב״א", "ב״ח", "רש״י פסחים קט ע״א"...). A plain translation of a single word (Aramaic/rare word) needs no source – leave it without one.
3. If the biur says something the source does not say, or is inaccurate – correct it to what the source says (short, clear Hebrew), with `|| source`.
4. If no source supports it at all and it is not a plain word translation – delete the B line.
5. Then read the Beis Yosef of the siman once more: where it explains a point in the Tur that a reader would not understand without it (who is meant, why, what a word means, the reasoning of a din) and there is no biur on that line – add ONE short B line under it with `|| בית יוסף`. Be sparing: only what the reader really needs; no chiddushim, no other shitos, no halacha lemaase. The volumes are close to their page limit, so prefer short biurim and add only where clearly needed.
6. Never quote long passages; a biur is one or two short sentences in plain Hebrew.

## Strict limits
- Siman ר״מ (240.txt) – don't touch at all. In any siman, don't add or expand biurim on lines about matters between husband and wife, nidda or tznius; if such a line already has a biur, leave it as is.
- Don't change Tur text (`L` lines) except nothing; don't change @@ refs; don't touch the SA block.
- Work only in the files in your list.

## Log
Append to `/home/claude/tur/tmp/bycheck_log_<your group number>.md`, one line per change: `siman | fixed/added/deleted/sourced | short note`. At the end give totals.

## Check after each file
`python3 - <<'E'` … verify the file still parses: every line starts with one of `#`, `H`, `L`, `B`, `S`, `R`, or is blank; and the count of L lines is unchanged (compare with `grep -c '^L ' file` before you start).
