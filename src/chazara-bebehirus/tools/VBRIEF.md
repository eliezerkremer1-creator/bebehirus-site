# Brief: verifying a "שאלות לחזרה" questions file

You check a file of chazara questions on a perek of Gemara, written by someone else, and **fix it in place**. It is printed for a kollel; any error embarrasses the editor. First read /home/claude/cb/lines/QBRIEF.md (the writer's brief) – every rule there applies.

File format: `@daf` lines (e.g. `@כג`), each followed by `- question` lines. Keep this format exactly; no numbering, no comments.

## Check every question against the Gemara text (clean.txt)
1. **Names and attributions:** who said / asked / answered – exactly as in the text. Fix or remove a wrong one; if the text doesn't say who, don't name anyone.
2. **Quotes:** every word inside ״…״ must appear in the text (search for it). Fix misquotes.
3. **Steps:** the question must not invent a kushya, teretz, proof or conclusion that is not in the text, or mix two sugyos.
4. **Daf:** the question sits under the daf where its material is, by the `{G:..}` markers. Move it if wrong (keeping the per-daf limit).
5. **Length:** 1–2 short sentences. Shorten longer ones.
6. **Count:** at most 6 per daf (2–3 for a partial daf at the start/end of the perek). Remove the weakest if over.
7. **No answer inside the question** – remove any teretz, din, conclusion, the content of a kushya when it asks "מה הקשו", both sides of a safek when it asks "מה הספק", and every bracketed hint. Keep only the identifying words.

Make a backup of the original file in your own folder under /tmp first. Write only to the questions file. Report briefly: what you changed, and the final count per daf.
