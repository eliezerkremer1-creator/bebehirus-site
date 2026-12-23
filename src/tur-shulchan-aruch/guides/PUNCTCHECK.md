# Punctuation / phrase-break check (author's request)

The author found: "ואם הוא איטר – יד שמאל דידיה הוא ימין" — the dash split the idiom "איטר יד"; correct: "ואם הוא איטר יד – שמאל דידיה הוא ימין". Go through every file in your list and find places where OUR added punctuation or line division breaks the meaning:
- a dash (–), comma, semicolon, colon or period placed in the wrong spot (splitting an idiom/smichut/name, or attaching a word to the wrong clause);
- a line break (one L line ending / next beginning) in the middle of a phrase so a word sits on the wrong line;
- quotation marks ״…״ opened/closed around the wrong words;
- an abbreviation opened wrongly (e.g. ר״י as the wrong name where context/BY shows otherwise) — only if certain.
Check both the Tur lines (L before #SA) and the #SA block (S / L / R lines). Read for sense; when unsure check the Beis Yosef / Gemara / Mishna Berura (texts in /home/claude/tur/src, yd/src, eh/src, cm/src; `python3 tmp/by2.py eh|cm N` for EH/CM BY).

Rules: NEVER change, add or delete a word or letter of the Tur/SA text — only move/replace punctuation marks and move words between adjacent lines (keeping every word, same order). Keep @@ refs attached to the right line (if you move words across lines so a ref no longer fits, keep refs as they are unless clearly wrong). Don't touch B lines except punctuation errors of the same kind. Fix only what is clearly wrong; taste-level alternatives are left. Other agents work on other files in parallel – edit only your files.
Verify after: for each touched file, the sequence of words (strip nikud and all punctuation –,;:.?!״׳"'()[] and @@ parts) of Tur lines and of the #SA block is identical to before (backup: bak/before_punct.tgz, extract to /tmp/punctbk_<N>).
Log each fix in tmp/punct_log_<N>.md as: file:line | before → after (short excerpt) | reason. Report briefly in English: number of fixes, 5–8 notable examples (Hebrew before→after), doubtful places left.

## Additions (second wave)
- You MAY merge two adjacent L lines into one when a line would otherwise be a stranded fragment (1–3 words cut from its phrase) — keep both @@ refs (join with "; " if both exist and differ; drop a "המשך…" ref if it merges into its own source line).
- Also fix: a wrongly opened abbreviation when certain (e.g. "י״א" = eleven opened as "יש אומרים"; "פ׳" = פירוש opened as פרק) — check the source SA/Tur text in src; a missing space joining two words (e.g. "מתאבל" for "מת אבל"). Log these separately as "text" fixes. These are the only allowed word-level changes.
- Read B lines too.
- If a siman's Tur text or SA block has no punctuation at all, list it in your report (do not punctuate).
