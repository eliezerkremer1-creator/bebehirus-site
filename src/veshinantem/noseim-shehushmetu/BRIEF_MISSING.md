# Brief: questions on the topics left out of the "ושננתם" bank

Context: a Charedi cheder (Talmud Torah Dover Shalom, Meitzad), program "ושננתם". The program's question bank deliberately left out topics of tzniyus (man and woman, arayos, birth, tahara, zenus imagery, etc.). The program coordinator (Nathaniel Zilberman) now asks for questions on exactly those omitted topics, and Eliezer (the user) asked us to prepare questions on everything on that list. The list is /home/claude/w/miss/list.txt (text of the PDF; you may also read /home/claude/w/miss/list.pdf with pdftotext -layout).

## What to make, per omitted item
1. **שאלות חזרה** (review): question + answer, following the pesukim/mishna in order.
2. **שאלות מבחן** (test): question + 4 options, the correct one FIRST in the data (it is shuffled when printed), three truly wrong ones.

How many:
- Tanach: review = max(1, round(pesukim × 0.7)) for the omitted pesukim; test = max(1, round(review / 3)).
- Mishnayos: review = about 1–2 per mishna (2 for a long mishna); for an item that is only part of a mishna, 1–2; test = max(1, round(review / 3)).

## How to write – THE TZNIYUS LINE (most important)
These questions are for children in a Charedi cheder. Write them **plainly, briefly and generally**, the way a G-d-fearing rebbe would say it to boys:
- Ask the facts of the story and the halacha in general terms: who, what happened in general, what the din is, what the Torah commands, what the punishment or the outcome was. E.g. Dinah: "מִי הִיא דִּינָה?", "מָה עָשׂוּ שִׁמְעוֹן וְלֵוִי לְאַנְשֵׁי שְׁכֶם?", "מָה אָמַר יַעֲקֹב לְשִׁמְעוֹן וּלְלֵוִי?". Arayos: "מָה אָמַר ה׳ עַל מַעֲשֵׂה אֶרֶץ מִצְרַיִם וְאֶרֶץ כְּנַעַן?", "מָה יַעֲשֶׂה הָאָרֶץ לְמִי שֶׁמְּטַמֵּא אוֹתָהּ?" – not the list of forbidden relations in detail.
- Use the Torah's / Mishna's own clean terms (אִסּוּר עֶרְוָה, טֻמְאַת זָב, יוֹלֶדֶת, סוֹטָה, גֵּט, יִבּוּם, חֲלִיצָה, כְּתֻבָּה, קִדּוּשִׁין) – never describe acts, bodies, or anything graphic. Never explain what a term physically means.
- Mashal imagery of zenus in Nevi'im (Hoshea, Yirmiya, Yechezkel 16 and 23, etc.): ask only what the mashal is about (the nimshal: avoda zara, leaving Hashem), the punishment and the nechama.
- Violence: the facts only, no gory details.
- Halachic Mishnayos (Yevamos, Kesubos, Sotah, Gittin, Kiddushin, Niddah, Zavim, etc.): ask about the dinim and the shitos (מַחֲלֹקֶת, who says what), numbers, lists, kinds of documents, how much, when, who is obligated – the legal structure, in clean language. Skip a clause only if it cannot be asked without describing something immodest; then ask on another clause of the same mishna.
- If a specific item truly cannot be asked even this way, write one general question on its surrounding context and note it in your report.

## All the other rules (mandatory)
1. Only from the text (pesukim / mishna). Not Rashi, midrash or outside knowledge.
2. ONE clear answer per question; a child who knows the text must not be able to give another true answer. Avoid "מָה כָּתוּב עַל X", "מָה אָמַר" when several things were said, one item of a list, name-vs-description confusion.
3. Every question stands alone: say the sefer context (who, which event, which mishna's subject) inside the sentence. No pasuk/perek/mishna numbers in questions. No "עוֹד", "שָׁם", "לָהֶם" pointing to a previous question.
4. Wording exactly as the text: no added adjectives or reasons; command stays command; future stays future.
5. Complete answers. No question gives away another question's answer.
6. Quotes in ״…״ exact (check with NFC in python against the text).
7. Fully vocalized Hebrew. Hashem = ה׳. אֱלֹקִים / אֱלוֹקַּ with ק when it refers to Hashem; ה for avoda zara or "gods"; "אִישׁ הָאֱלֹקִים" with ק.
8. Test: exactly 4 distinct options, correct first; every wrong option truly wrong (not true elsewhere in Tanach/Chazal, not partly true, not by another count); same category; the correct one must not stand out by length.

## Texts
- Tanach (vocalized, one pasuk per line, `=== פרק X ===`): /home/claude/w/tanach/<sefer>.txt  (names: בראשית, שמות, ויקרא, במדבר, דברים, יהושע, שופטים, שמואל א, שמואל ב, מלכים א, מלכים ב, ישעיהו, ירמיהו, יחזקאל, הושע … מלאכי, תהילים, משלי, איוב, שיר השירים, רות, איכה, קהלת, אסתר, דניאל, עזרא, נחמיה, דברי הימים א, דברי הימים ב)
- Mishnayos (vocalized, `=== פרק X ===`, lines "משנה: text" where the label is the mishna letter): /home/claude/w/mishna/<מסכת>.txt
For a list item given only by topic (e.g. "האשה הכושית", "נשי גדעון"), find the pesukim yourself and state the range you covered.

## Output – a python data file you write to /home/claude/w/miss/out/<your_part>.py
```
SECTIONS = [
  {"title": "בְּרֵאשִׁית · פָּרָשַׁת וַיִּשְׁלַח · פֶּרֶק ל״ד (דִּינָה)",
   "src": "לד, א–לא",
   "review": [("question?", "answer (לד, ב)."), ...],
   "test": [("question?", ["correct","wrong","wrong","wrong"]), ...]},
  ...
]
```
Keep the list's order. Title: sefer · parsha/perek (or masechta · perek) · short neutral topic word (vocalized).
Work in your own scratch folder /home/claude/w/tmp_<your_part>/. Do a separate self-review pass on every question against the rules above before finishing. Then check: the file imports, every test item has 4 distinct options.
Report ONLY: the file path, number of sections, review and test totals, and any item you could not ask (with the reason). No content.
