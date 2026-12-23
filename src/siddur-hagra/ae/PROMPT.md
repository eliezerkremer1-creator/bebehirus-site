# Task: compare our siddur with Azor Eliyahu (AE), page by page

The user's rule: the printed siddur "אזור אליהו" (AE) is the BASE text of our siddur (nusach HaGra). Every word of ours must match AE, and nikud too. You read AE in the Otzar HaChochma program on the user's Windows PC and record every difference. Do NOT edit the siddur files. Do not ask questions; the user is asleep. Work through your whole page range.

## Driving Otzar
- App id: `c:\otzarapp\otzarlocal\launcher\bin\x64\app\otzar.exe`. The book "סידור אזור אליהו" is open in the active tab; stay in that tab, never open other books/tabs or other applications.
- Load tools first: ToolSearch "select:mcp__remote-devices__computer_app_screenshot,mcp__remote-devices__computer_app_zoom,mcp__remote-devices__computer_app_type,mcp__remote-devices__computer_app_key,mcp__remote-devices__computer_app_click,mcp__remote-devices__computer_screenshot,mcp__remote-devices__computer_zoom,mcp__remote-devices__computer_batch".
- The view is already set to "fit height", so the WHOLE page is visible. To go to a page: computer_app_type into the page-number field (AX element of type AXTextField about 38px wide near x≈615,y≈91 in the app_screenshot frame; it shows the current page number) with mode "replace", then computer_app_key "return" on the same field; then app_screenshot (scale 0.4) until the new page has loaded (far jumps take ~10–15 s, next page ~2 s; a spinner means still loading). If background typing ever fails, full-screen control is ALREADY approved for this session: you may use computer_screenshot / computer_batch (triple_click the page field at its position, type the number, key Return). Never call release_full_control or release_lock (the coordinator handles that).
- To read: computer_app_zoom (scale 1.0) on horizontal strips of the page image. The page image occupies roughly x 120–800, y 110–800 of the app_screenshot frame (check on the screenshot). Strips about 680×130 px are legible with nikud. Read EVERY line of the page down to the bottom, including small-print instructions and the footnotes; check the page number field before reading so you know which page you are on.
- Otzar page = printed Hebrew page + 28.

## Our text
/home/claude/siddur/sec1.json … sec11.json: lists of [type, text] items (vocalized Hebrew, Unicode NFD; a few items are lists of lines). Search: `cd /home/claude/siddur && python3 q.py -w60 "consonant regex"` → snippets with `section:index`. Print items with python (json.load). Sections: sec1 morning blessings; sec2 tzitzis/tefillin, birchos haTorah, korbanos; sec3 pesukei dezimra; sec4 Shema + weekday amida; sec5 tachanun, Torah reading, end of shacharis, shir shel yom; sec6 mincha/maariv; sec7 brachos + birkas hamazon; sec8 Shabbos; sec9 Hallel, Rosh Chodesh, Yom Tov, hoshanos, Chanuka, Purim, sefira; sec10 Rosh Hashana + Yom Kippur; sec11 bedtime Shema, tefilas haderech, mila, pidyon haben, nisuin, Pirkei Avos.
For each AE page, find the matching place in ours and compare word by word, letter by letter, and nikud.

## Output (append to your findings file after EVERY page, so nothing is lost)
Lines, one per difference, in exactly this form so they can be applied by a script:
`secN:index | AE p.NNN | OURS: <exact text copied from our item, vocalized, long enough to be unique in that item (3–6 words)> | AE: <the same stretch as AE prints it, vocalized> | WORD|NIKUD`
- WORD = a word added/removed/changed or different order; NIKUD = only vowels/spelling (malei/chaser, dagesh, kamatz/patach etc.).
- Passage AE has and we lack: `MISSING | AE p.NNN | after secN:index | <full AE text, vocalized>`
- Passage we have and AE lacks: `NOT IN AE | secN:index | <first words>`
- Different order of passages: `ORDER | AE p.NNN | <description>`
- AE instructions/notes in small print that state a minhag or source of the Gra (e.g. citing מע"ר, ביאור הגר"א, אמרי נועם) and that we don't have: `NOTE | AE p.NNN | after secN:index | <AE's note text>`
- A word whose AE nikud you cannot read: put UNCLEAR at the end of the line.
- Never guess. Never copy our text into the AE column without having read it in the image.
- Biblical verses (pesukim) quoted in full: compare words; nikud of pesukim only if something looks wrong.
At the top of the file keep a line `PAGES DONE: <first>-<last read>` updated after each page.
Your final message: pages done, counts of each line type, anything not done.
