# Brief: strict review of the "missing topics" question files

Read first, in full: /home/claude/w/BRIEF_MISSING.md (the rules these files were written by – especially THE TZNIYUS LINE), and the project skill /home/claude/w/SKILL.md if it exists.

Then go over EVERY review question and EVERY test question in your file, one by one, against the text (/home/claude/w/tanach/<sefer>.txt or /home/claude/w/mishna/<מסכת>.txt). Fix in place. Check especially:
- **Tzniyus**: plain, brief, general; nothing that describes acts, bodies, physical details; clean Torah/Mishna terms only. Anything over the line – rewrite more generally, or replace with a question on another clause/pasuk of the same item. This is the most important check.
- **One clear answer**: could a child who knows the text give another true answer? (one item of several, "מָה אָמַר" with several sayings, name vs. description, vague "מָה כָּתוּב עַל").
- **Only from the text**; wording exactly as the text; complete answers.
- **Stands alone**: context inside the sentence; no numbers of pasuk/perek/mishna; no עוֹד/שָׁם/לָהֶם pointing elsewhere; no question gives away another's answer.
- **Quotes exact** (NFC check in python; ק/ה in Hashem's names treated equal).
- **Spelling**: full nikkud; ה׳; אֱלֹקִים with ק for Hashem; ה for avoda zara.
- **Tests**: 4 distinct options, correct first, every wrong option truly wrong (not true elsewhere, not partly true, not by another count, e.g. a different shita in the same mishna), same category, correct not standing out.
Keep the file structure (SECTIONS list). You may adjust counts slightly only if a question must be dropped. Re-run: the file imports, 4 distinct options each.
Use scratch folder /home/claude/w/tmp_rev_<part>/. Report ONLY: number of fixes, and 3 short before → after examples in Hebrew with the reason.
