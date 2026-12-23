# Brief: writing "שאלות לחזרה" (chazara questions) on a perek of Gemara

These questions are printed at the end of each perek in a booklet for a kollel ("חזרה בבהירות"). A talmid reviews the perek and tries to answer each question from memory. Any mistake (a wrong name, a wrong attribution, a misquote, a step that is not in the Gemara) embarrasses the editor in front of the kollel, so accuracy is critical.

## Input
`clean.txt` – the Vilna Gemara text of the perek. `{G:כג.}` / `{G:כג:}` mark where each amud starts; `{LBL:משנה}` / `{LBL:גמרא}` are labels; `(ספר פרק, פסוק)` are pasuk references.

## Output format (exactly this, Hebrew, nothing else in the file)
```
@כג
- question
- question
@כד
- question
```
One `@daf` line per daf (the daf number only, no amud: `@כג`, not `@כג.`), in order, then one `- ` line per question.

## Rules
1. **Placement:** each question goes under the daf where its material is in the text, by the `{G:..}` markers (material between `{G:כג.}` and `{G:כד.}` belongs to daf כג). If a sugya crosses a daf boundary, put it where most of it is.
2. **Count:** 5–6 questions per full daf, never more than 6. A partial daf at the start or end of the perek (only part of it is in this perek) gets 2–3.
3. **Length:** each question is 1–2 short sentences. It may have two linked parts ("מה הקשו, ומה תירצו?"), not more.
4. **Follow the shakla vetarya:** ask about the main steps – the Mishna's din and machlokes, the kushya, the teretz, the proof, the Amora's position and reason, the drasha from a pasuk.
5. **Accuracy:** every name, attribution ("ר׳ יוחנן אמר…", "רבא הקשה…") and every quoted word must match the text exactly. Do not invent a step, a speaker or a conclusion that is not in the text. If you are not sure who said something, ask without naming the speaker.
6. **Never put the answer inside the question** (the most important rule – the editor objected strongly to this). A question may quote only the words that *identify* the sugya: the opening words of a kushya ("״ורמינהו״"), the Amora's name, the pasuk or Mishna words being discussed. It must NOT contain:
   - the teretz, the din, the conclusion, or what was learned from the pasuk;
   - the content of the kushya when the question asks "מה הקשו";
   - the two sides of a safek when the question asks "מה הספק";
   - bracketed hints like (״דלא שלטא בה עינא״) or (במחיקה ובקומץ).
   Bad: "מה הקשו מ״הא לאו הכי פטור״, ומה תירצו ״בשוגג״?" (gives the kushya and the teretz).
   Good: "על דברי רב הונא – מה הקשו מהברייתא ״השוחט בשבת״, ומה תירצו?"
7. Style: plain Hebrew, abbreviations as in the Gemara (ר׳, ר״ש, א״ר), quotes in ״…״. Number nothing (the numbers are added in print).

## Example of good questions
```
@ב
- מה דרש ריש לקיש כשהיה פותח בסוטה, ומאיזה פסוק?
- ״איני והא אמר רב יהודה אמר רב ארבעים יום קודם יצירת הולד״ – מה הקושיא, ומה התירוץ?
- במה נחלקו ר׳ אליעזר ור׳ יהושע במשנה?
```

## Before finishing
Re-read every question against the text: names, attributions, every quoted word (search it in clean.txt), the right daf, length, at most 6 per daf, and no answer inside. Fix what is wrong. Any script you use goes in your own folder under /tmp. Report briefly: the file written and the number of questions per daf.
