# Tur Even HaEzer / Choshen Mishpat – three checks in one pass

Files: /home/claude/tur/eh/data/*.txt and /home/claude/tur/cm/data/*.txt (DSL as in OC/YD; eh has 154b.txt = סדר הגט, 169b.txt = סדר חליצה).
Backups before this pass: /tmp/bk_eh/data/… and /tmp/bk_cm/data/… (same file names).
Beis Yosef for siman N: `python3 /home/claude/tur/tmp/by2.py eh N` or `… cm N` (raw: eh/src/בית יוסף.txt, cm/src/בית יוסף.txt). Bach: eh/src/בח.txt, cm/src/בח.txt. Gemara: <eh|cm>/src/plain_<מסכת>.txt. Rambam: <eh|cm>/src/rambam/. Tanach tools: /home/claude/tanach/pes.py, apply.py. Quote extractor example: /home/claude/tur/tmp/g3/ext.py.

For every siman in your list, in this order (read each guide fully first; their paths are for OC – use the paths above):
1. **Biurim vs. the Beis Yosef** – /home/claude/tur/tmp/BYCHECK.md.
2. **Pesukim** – /home/claude/tur/tmp/PESGUIDE.md. Keep the Tur's own letters (only add nikud; never add/drop a letter – do it by hand where apply.py would). No `&[a-z]*;` left.
3. **A source for every line** – /home/claude/tur/tmp/SRCGUIDE.md. Two rules from the author, strictly:
   a. EVERY מראה מקום the Beis Yosef gives must appear, written as the BY gives it even if you cannot verify it locally (if our Gemara has the words on another amud, use ours). Where the BY gives no place, nothing is needed.
   b. A line with no @@ is read as "the Tur's own words". So a line that continues the source of the line before (a sentence split over lines) MUST get "@@ המשך הגמרא, שם" / "המשך דברי הרא״ש, שם" etc. Plain "המשך X" without ", שם" only when another source came in between. Lines that are truly the Tur's own (פירוש, כלומר, ונראה לי, his reason/summary) stay without @@. A line where the Tur names a Rishon gets the place if the BY gives one.

Strict limits:
- EH simanim with NO biurim at all (only refs and nikud on pesukim; delete no existing text but add/expand no biur, and if a B line exists there, leave it unchanged): ה, ז, יא, יג, טו–כו, לג, סג, סח, עו, עז, קטז, קיז, קיט, קמח, קמט, קסו, קעב, קעג, קעז, קעח. Also in any other siman: no biur on any line about intimacy, arayos, matters between husband and wife, nidda or tznius.
- Don't touch #SA blocks. Never change a Tur word: after each file verify the joined Tur text (nikud stripped, maqaf→space, ״ removed, @@ part removed) equals the backup, and #SA is byte-identical.
- Log to /home/claude/tur/tmp/ehcm_log_<group>.md (a line per siman + totals + doubtful places). Report at the end briefly in English: biurim sourced/fixed/added/deleted, pesukim vocalized, lines given a source, lines split, wrong dafs fixed, doubtful places, and readings in the Tur that look like misprints (leave them as printed).
