# Convert to Nathaniel's "ושננתם" question-bank format

Nathaniel (the program) wants ONE bank per unit. Every bank question = question + correct answer + 3 wrong answers (מסיחים). The program builds review sheets and tests itself from the bank.

Input: one or more files in /home/claude/w/miss/out/*.py, each with
SECTIONS = [{"title","src","review":[(q,a)],"test":[(q,[correct,w,w,w])]}]
Texts: /home/claude/w/tanach/<ספר>.txt ("=== פרק X ===", "v: text"), /home/claude/w/mishna/<מסכת>.txt.
Rules of the skill (still apply): /home/claude/w/SKILL.md. Tzniyus line: /home/claude/w/BRIEF_MISSING.md (THE TZNIYUS LINE) — never loosen it.

## Units
- Torah: unit = parsha. Name: "פרשת בראשית".
- Nach: unit = 4 perakim of one sefer, counted from perek א: א–ד, ה–ח, ט–יב… (last unit may be shorter). Name: "שמואל א פרקים יז–כ", "תהלים פרקים מה–מח", "הושע פרקים א–ד" (each sefer of Trei Asar separately; שמואל/מלכים/דברי הימים א and ב separately).
- Mishna: unit = 4 perakim of one masechet, same counting. Name: "משניות יבמות פרקים א–ד".

## What to produce
1. Turn EVERY review question into a bank question: keep the question, make the correct answer SHORT (strip references like "(א, ב)", strip trailing period, keep exact quotes in ״…״ if they are the answer but trim to the essential words), and write 3 wrong answers.
2. Add every test question as a bank question too, unless it asks the same thing as a review question already in the bank (then drop the duplicate, keep the better one).
3. Put each question in its unit (by the perek it comes from). Inside a unit, order by perek/pasuk/mishna.
4. Whole masechtos that were written in full (יבמות, כתובות, סוטה, גיטין, קידושין, נדה, זבים): each full 4-perek unit should have about 50 questions, spread evenly over all its perakim/mishnayos. If you have more than ~55, drop the weakest/most repetitive to reach 50 while keeping the spread; if fewer, leave as is (do NOT invent new questions on tzniyus material; you MAY add clean new questions on mishnayos that have none, from the text, to approach 50).
5. Supplementary items (the "missing topics" lists — Torah, Nach, and Mishna items from other masechtos): these are additions to units that already exist in Nathaniel's bank. Do not pad them to 50. Just group them under their unit name.

## Distractor rules (strict)
- Same subject and same form as the correct answer, about the same length, plausible to a child who didn't learn — but clearly wrong by the text.
- Never another opinion stated in the same mishna/pasuk, never something that is also true, never a din that is right in a slightly different case.
- No "כל התשובות נכונות", no joke answers, no answer that gives itself away by length or wording.
- Names: use other names from the same sefer/masechet. Numbers: nearby plausible numbers.
- Full nikud on everything (questions, answers, distractors). Hashem = ה׳, אלקים with ק.
- Questions only on what is explicitly written in the pasuk/mishna; never "באיזה פרק / באיזה פסוק".
- Keep the tzniyus line: distractors must be as clean as the questions.

## Output
Write /home/claude/w/miss/bank/<part>.py :
UNITS = [ {"unit": "פרשת וירא", "kind": "full" or "supplement", "qs": [ (q, correct, w1, w2, w3), ... ]}, ... ]
Units in learning order. Then verify: file imports; every tuple has 5 non-empty, distinct strings; quotes ״…״ in questions/answers match the text (NFC); count per unit. Then do one separate self-review pass over every distractor against the rules above and fix.
Report: units with counts, and anything you dropped or added. Keep the report short.
