# Brief: laying out a Gemara chunk "מחולק לפי הענין"

You get a chunk of Vilna Gemara text (no nikud) with markers. Your job is to lay it out line by line, by the flow of the sugya, the way a talmid chacham would set it in a printed "גמרא מסודרת". This text is printed for a kollel: **you may not change, add or drop a single letter.**

## Input markers (keep every one, exactly as written, in the same place in the text)
- `{G:כג.}` / `{G:כג:}` – start of a new amud. Keep it exactly where it is, inside the flow (it may end up at the start or in the middle of a line).
- `{LBL:משנה}` / `{LBL:גמרא}` – put each one alone on its own line.
- `(תהילים קכה, ג)` – a pasuk reference. Keep it exactly where it is (right before the quoted pasuk) – do not move it, change it or delete it.

## What you may change (only this)
1. **Line breaks.** One line = one unit of thought: a question, an answer, a statement of an Amora, a step of the shakla vetarya, a case in a Mishna/Baraisa list. A line is usually 3–14 words. Every line starts at the right edge; no indentation.
2. **Blank lines** between topics (a new sugya, a new Mishna, a new "תנו רבנן" etc.). Not between every line.
3. **Punctuation** at line ends or inside: `, . : ; ? !` and the dash ` - ` (e.g. "נוהגין היינו -"). Use `?` for real questions (קושיא), `!` for a strong kushya/proof, `:` after "אמר רבי פלוני" when his statement follows on the next line, `.` or `,` elsewhere. Keep the Vilna `:` at a mishna/sugya end.
4. **Quote marks** ״…״ around a quoted pasuk or a quoted Mishna/Baraisa words (use the Hebrew gershayim ״ ).
5. **Bold names** with `**…**`: only the names of Tannaim and Amoraim together with the formula that opens their statement, e.g. `**אמר רב יהודה אמר שמואל**:` / `**רבי מאיר** אומר:` / `**א״ר יוחנן**:` / `**חכמים אומרים**:`. NEVER bold תנו רבנן, ת״ר, תניא, תנא, תני, אידך, ורמינהו, איתמר, מתיבי, or words that are not a name.
6. **A missing pasuk reference:** if a pasuk is quoted with no reference and you are *sure* which pasuk it is, you may add `⟦ספר פרק, פסוק⟧` right before it (e.g. `⟦שמות כא, יט⟧`). Only when sure. Never for a Mishna or Baraisa.

Nothing else: no letters added or removed, no abbreviation opened or closed (ר׳, א״ר, וגו׳ stay exactly), no word order change, no nikud, no comments.

## Example (input → output)
Input: `{LBL:משנה} הישן תחת המטה בסוכה לא יצא ידי חובתו אמר ר׳ יהודה נוהגין היינו שהיינו ישנים תחת המטה בפני הזקנים ולא אמרו לנו דבר {LBL:גמרא} והא ליכא עשרה תרגמא שמואל במטה עשרה:`
Output:
```
{LBL:משנה}
הישן תחת המטה בסוכה - לא יצא ידי חובתו.
אמר **ר׳ יהודה**:
נוהגין היינו -
שהיינו ישנים תחת המטה בפני הזקנים,
ולא אמרו לנו דבר.

{LBL:גמרא}
והא ליכא עשרה?
**תרגמא שמואל**: במטה עשרה:
```

## How to work
- Read the whole chunk first and understand the sugya; then lay it out **by hand, by understanding** – do not write a script that splits lines mechanically (by words, by punctuation, by keywords). A mechanical layout will be rejected.
- Write the output file `oNN.txt` for each input `cNN.txt`, in the same folder. Write nowhere else.
- **Check before finishing:** write a small check script in your own unique folder under /tmp (e.g. /tmp/lay_<random>/chk.py) that compares, between cNN.txt and oNN.txt: (a) the sequence of Hebrew letters א–ת outside `{…}`, `(…)` and `⟦…⟧`; (b) the list of `{…}` markers and `(…)` references, in order. Both must be identical. Fix any difference and re-check until it is identical.
- Report briefly: files written, check result, and any ⟦⟧ references you added.
