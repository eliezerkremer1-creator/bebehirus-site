# Tur Yoreh Deah – three checks in one pass

Files: /home/claude/tur/yd/data/NNN.txt (DSL as in OC). Backup before this pass: /tmp/bk_yd/yd/data/NNN.txt.
Beis Yosef for siman N: `cd /home/claude/tur/yd/src && python3 ../scripts/by.py N 100000` (raw: yd/src/בית יוסף.txt). Bach: yd/src/בח.txt. Gemara: yd/src/plain_<מסכת>.txt. Rambam: yd/src/rambam/. Tanach tools: /home/claude/tanach/pes.py, apply.py.

Do these three things for every siman in your list, in this order (read each guide fully first):

1. **Biurim vs. the Beis Yosef** – follow /home/claude/tur/tmp/BYCHECK.md (paths there are for OC; use the YD paths above). 
2. **Pesukim** – follow /home/claude/tur/tmp/PESGUIDE.md. Use a gershayim-aware quote extractor (example: /home/claude/tur/tmp/g3/ext.py) on your files – there is no ready candidate list for YD. Keep the Tur's own letters when vocalizing (only add nikud; never add a ו or other letter the Tur doesn't have). Grep afterwards for `&[a-z]*;` – must be none.
3. **A source for every line** – follow /home/claude/tur/tmp/SRCGUIDE.md (backup path for YD is /tmp/bk_yd/yd/data/NNN.txt). In interleaved cases (a different source between), write "המשך המשנה" etc. WITHOUT ", שם".

YD-specific strict limits:
- Simanim on nidda / tevila / intimacy (קפ״ג–ר and any other line about matters between husband and wife, nidda or tznius): add NO biurim and do not expand any; you may only add plain source refs and nikud to pesukim there.
- Don't touch #SA blocks. Never change a Tur word (verify the joined Tur text against the backup after each file).
- Log to /home/claude/tur/tmp/yd_log_<group>.md. Report at the end: biurim sourced/fixed/added/deleted, pesukim vocalized, lines given a source, lines split, doubtful places.
