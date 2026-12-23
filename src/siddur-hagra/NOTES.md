# סידור נוסח הגר"א – מצב העבודה

שיטה: בסיס = אשי ישראל (סריקה /mnt/user-data/uploads/52147dca-Hebrewbooks_org_21127.pdf, עמודים ב-/home/claude/sid/pg/p-NNN.png 200dpi).
טקסט מוקלד מאוצריא: /tmp/Otzaria_otzaria-library MoreBooks/.../סידור אשכנז.txt ; פסוקים מספריא (pas.py).
השוואה לאזור אליהו באוצר החכמה (במחשב, אפליקציה Otzar). במקום שאזור אליהו שונה – מכריעים לפי מקור (מעשה רב /home/claude/src/maaseh_rav.txt, ביאור הגר"א gra_oc.txt). אין מקור מכריע – נשאר אשי ישראל.
השם: יְהֹוָה. בלי הלכות. סוגריים מרובעים כמו באשי ישראל.

## חלקים
1. סדר השכמת הבוקר – sec1.json (אשי ישראל עמ' 14-26) – הושווה לאזור אליהו. נשאר.
2. ציצית ותפילין, ברכות התורה, קרבנות – sec2.json (עמ' 29-42).
3. פסוקי דזמרה – מעמ' 43 ...
מפת אשי ישראל: שחרית 31-192; ברכות 193-; שיר השירים 196-; קבלת שבת 204-; ערבית 215-; שבת 222-299; פרקי אבות 302-; מוצ"ש 329-350; הלל 353; ר"ח מוסף 358; שלש רגלים 363-; ר"ה 390-422; יוה"כ 437-473; ספירה 477; מילה 486; מעשה רב 505-; כתר ארחות 526-; סליחות 548-; הושענות 576-.
אזור אליהו (אוצר החכמה): 709 עמ'; ציונים: סדר השכמת הבוקר, ברכות השחר, ציצית ותפילין, קרבנות, פסוקי דזמרה, ק"ש וברכותיה, שמונה עשרה, תחנון...

## הבדלים מול אזור אליהו (הוחלט להשאיר אשי ישראל אלא אם נכתב אחרת)
- יגדל: חסר באזור אליהו (לא נותנים טעם מפורש; בעיקר בנוסח פולין).
- עקידה: חסרה באזור אליהו. שו"ע א,ה – טוב לאומרה. נשאר.
- סדר ברכות: אזור אליהו מלביש לפני פוקח (שו"ע). הגר"א מו,א לא מכריע. נשאר.
- ואל תשלט (אשי ישראל, מבאר בפירושו) / ישלוט (אז"א). נשאר.
- תרים (אש"י) / תרום (אז"א). נשאר.
- על גב / גבי המזבח. נשאר.
- מה אנחנו (אש"י) / מה אנו (אז"א). נשאר.
- טלית קטן: אש"י "על מצות ציצית"; מעשה רב סי' טז: גם על ט"ק "להתעטף בציצית" – שונה לפי מע"ר.
- לשם יחוד, ומחכמתך, וארשתיך: אש"י בסוגריים; אז"א משמיט (הגר"א לא אמר לשם יחוד). נשאר בסוגריים.
- ברכי נפשי, מה יקר, יה"ר אחר ציצית: אז"א משמיט. נשאר.
- תפילין: ברכה שניה רק אם שח – אש"י ומע"ר כב מסכימים.
- ברכות התורה: אש"י "(וצאצאי צאצאינו)" ו"לשמה"; אז"א בלי. נשאר. אז"א אין ברכת כהנים/אלו דברים (סומך לתמיד).
- קרבנות: אז"א – ושחט (ויקרא א,יא) לבד ואחריו והפשיט (א,ו-ט); אש"י – א,ו-יג ברצף. נשאר.
- קטורת: אז"א בלי "אתה הוא ה' אלהינו שהקטירו", ונוסח קצר "פטום הקטרת: הצרי והצפרן..." (סדר פטום הקטורת). נשאר אש"י (תנו רבנן...).
- מזמור שיר חנוכת הבית: אש"י בסוגריים; מע"ר כו – אין אומרים בציבור. נשאר בסוגריים.
מצב: sec1+sec2 נבנו. הבא: פסוקי דזמרה מאש"י עמ' 43. קבצים: build.py (PDF), build2.py, pas.py, sid/tef.py (חיתוך תפלה מעמוד).
## sec3 פסוקי דזמרה (build3.py) – בסיס = אש"י: מזמורי שבת בתוך שחרית (19,34,90,91,135,136,[33 קטן],92,93). שינויים: בלי "ה׳ מלכותה קאם / כי בא סוס" (מע"ר כט); חצי קדיש לפי מע"ר נד (יתגדֵל בצירי, כִּרעותה, בלי ויתהלל). אז"א: "האל אב הרחמן" (בלי ה) – לא מכריע, נשאר "האב" כאש"י.
## sec4 ק"ש ושמו"ע (build4.py) – בסיס תואם אש"י (בדקתי עמ' 95-150). שינויים: וְקֹנֵה הכל; מטובָה; ואשי ישראל. ותפלתם; וְכָל החיים (קמץ); מודים דרבנן "ברוך [אתה ה׳] אל ההודאות"; פורים "את גמולו על ראשו" בלי (ועשית עמהם נס); בזמן הזה; נקדש בסוגריים (מע"ר מד); הערת ה׳ אלהיכם אמת לדעת הגר"א; כן יהי רצון בברכת כהנים (מע"ר מו).
הבא: תחנון (אש"י עמ' pdf ~151+), סוף התפלה, שיר של יום.
## sec5 תחנון–סוף שחרית (build5.py): בלי ויאמר דוד (מע"ר מט); שומר ישראל בהערה רק בת"צ (נ); הוצאת ס"ת רק בריך שמה (קסד) – הודפס בקטן עם הערה; וזאת התורה + "על פי ה' יחנו" (אש"י), בלי עץ חיים; עלינו "וכסא כבודו", בלי ונאמר (נב); שיר של יום, ברכי נפשי בר"ח (קנז); בלי לדוד ה' אורי ולמנצח לבני קרח (נג); עשר זכירות, י"ג עיקרים.
## sec6 מנחה וערבית (build6.py): שמו"ע נלקח מ-sec4 בשינויים; שלום רב; ערבית מתחילה והוא רחום (סו); ברוך ה' לעולם בסוגריים קטן (סז).
הבא: ברכות הנהנין וברכת המזון (אש"י 193), קבלת שבת (204), שבת (222-299), פרקי אבות, מוצ"ש, הלל, ר"ח, רגלים, ר"ה, יו"כ, ספירה, מילה, קריאת שמע על המטה.
## Dec 16 – full draft
sec7 ברכות+בהמ"ז, sec8 שבת, sec9 מועדים (ר"ח, הלל, יו"ט, סוכות, חנוכה, פורים, ספירה, קידוש לבנה), sec10 ר"ה/יו"כ, sec11 קש"ע על המטה, תפלת הדרך, מילה, פדיון, נישואין, פרקי אבות.
מקור טקסט לשבת ואילך: Sefaria (Metsudah / Daat, תוקן ע"י /home/claude/sef/fix.py), common.py = כלים משותפים. build.py: שער+תוכן כשיש >1 קובץ.
מודים דרבנן: חתימה "ברוך אתה ה' אל ההודאות" בלי סוגריים (מע"ר מה, כאז"א).
טרם: השוואת שבת ואילך לאש"י ולאז"א מלה במלה; ביאור הגר"א לאבות.
build all: python3 build.py sec1.json ... sec11.json siddur_full.pdf

## Round 2 (IY word-by-word) progress
- sec7 brachos+benching: DONE (build7 edits). sec11 all: DONE (build11 edits + avos.py fixes; newdiffs.py records findings).
- Pipeline: make.sh -> builds, postfix.py, fixes8.py, avos.py. build.py strips U+0592 etc at render.
- Next: sec9, sec10, sec8 rest; then AE; then diffs + rebuild.
- Round 2 done for: sec7, sec11, hallel, RC musaf, YT kiddush/kedushas hayom/musaf (partial), chanuka, purim, sefira, RH SE + musaf start, kol nidre; AE sample for shabbos.
- NOT yet read by eye: rest of RH musaf, YK + neila, tal/geshem, hoshanos, shabbos mincha, motzaei shabbos; AE for shabbos/YT beyond samples.

## Round 4 (16 Dec 2026, night) – eyeball pass vs IY scans, fixes in yiy.py (runs last in make.sh)
Method: `cd /home/claude/sid && python3 mv.py PAGES` -> /tmp/mNNN.png (main-text crop; pv.py -> /tmp/vNNN.png full page); print mine with `python3 pc.py secN.json a b` (consonantal).
AE works via Otzar (request access to otzar.exe only; page box (621,97); zoom [37,110,817,800]; one page per view after "fit height"; wait ~8s after jump).
Done so far (IY pages): 238-263 shacharis Shabbos, 273-283 musaf, 284 kiddusha rabba, 291-293 mincha, 210-214 lecha dodi/bameh madlikin, 220 hashkiveinu, 229-231 shalom aleichem/kiddush.
Found & fixed: Nishmas "אין לנו מלך אלא אתה" (no עוזר וסומך); אִלְּמִים; El Adon "לפני כבודו"; "(לו)" in Yismach Moshe; Shabbos-RC musaf without "קדשנו במצותיך" + "(זה קרבן שבת...)"; added Pitum haKetores/haShir/Tana dvei/Amar R' Elazar/kaddish derabanan after Ein Kelokeinu; mincha Shabbos closing bracha was MISSING (added, "וינוחו בם"); "ושמור צאתנו" in Shabbos hashkiveinu; Lecha Dodi last line; Bameh Madlikin wording; Ribon kol haolamim wording; benching al hanisim nikud.
Questions for Rav to add: kaddish derabanan IY has "וחיים טובים"/"ברחמיו" (mine not); IY benching Chanukah lacks "הרשעה" (kept); AE "פורס סכת שלום" vs IY "הפורש"; AE says "קוה אל ה'" verses before Ein Kelokeinu not in old siddurim (IY has them small); kedusha "תתגדל ותתקדש" nikud unclear in IY.
TODO: IY 232-237 zemiros, 264-272, 298, 329-350, YT 363-389, RH 390-436, YK 437-473, 474-499; then update newdiffs.py + rebuild + send.

## Round 5 (17 Dec): eyeballed IY 363-376 YT musaf, 392-420 RH, 437-472 YK/neila, 298, 338; fixes appended to yiy.py; diffs updated. Still not re-read: zemiros 232-237/341-350, Avos 302-328, al chet lines, 474-499, hoshanos 575-587, brachos 186-199.

## Round 6 (17 Dec): eyeballed Avos 302-328 (fixes in yiy.py), 474-476, 494-496, 191-195, al chet strips. Remaining: zemiros, hoshanos 575-587, tal/geshem, YT shacharis details; missing zemiros not added (Sefaria path not found).

## Rounds 7-8 (17 Dec): AE read for Shabbos shacharis (232-247), YT amida (350-352), RH (393-406). Questions added to newdiffs. AE not yet: end RH musaf, YK (after ~410), leil Shabbos full, zemiros, hoshanos. Other Gra siddurim in Otzar not opened.

## Round 9: AE YK 416-418 + RH musaf 407-410 read; questions added. AE remaining: al chet list, YK musaf, leil Shabbos full, zemiros, hoshanos, tal/geshem.

## Round 10: AE al chet 419-420, leil Shabbos 193-207, hoshanos 427-430 read. AE remaining: zemiros, tal/geshem, rest of hoshanos. Other Gra siddurim not opened.

## Round 11: found Hoshana Rabba 2nd half missing -> added in yiy.py from Sefaria 'Siddur Sefard, Sukkot, Hoshana Rabba' items 25-45 (matches IY 581-582 where checked; 583-586 not yet eyeballed). AE leil Shabbos kiddush + YT musaf pesukim read OK.

## Round 12: added from Sefaria Siddur Sefard (in yiy.py): Hoshana Rabba fixes; motzaei Shabbos zemiros (before havdala) + Hamavdil/Eliyahu (after); leil Shabbos Atkinu+Azamer+viyhe raava (before zemiros h); day Atkinu+Asader+Chai Hashem (after title kiddusha rabba). Not yet eyeballed vs IY: bemotzaei, agil, ish chasid, amar H' leyaakov, eliyahu hanavi (IY 340-344,347-348).

## Round 13: Eliyahu hanavi fixed per IY + Ribon haolamim added. Otzar: other Gra siddurim found by book search 'סידור הגר"א': שער נפתלי/אמרי שפר (תרנ"ה), אשי ישראל (מאלצאן), מוסד הרב קוק, מאורי הגר"א, תפלת אליהו (בני ברק תשכ"ח, 208 pp; opens in popup - maximize at (145,67), fit height (18,70), page box (963,70), page zoom region [380,95,810,785], bookmarks x~1310 y 440-730), תפילת אליהו (מוסד הרב קוק). Read in TE: minhagim list (last page), p.69-70 (kiddush, zemiros), 32, 36-38 (weekday amida end), 95-96. Pages: weekday amida ~28-38, leil Shabbos 69, shacharis Shabbos 71-96.

## Round 14: TE pages read: 103-105 (musaf, Shabbos RC), 109-113 (zemiros yom, mincha, seuda shlishis), 116-118 avos (not compared). TE gevuros prints 'משיב הרוח ומוריד הטל' in summer. Siddur text unchanged this round. Still to read in TE: weekday start, kabbalas Shabbos (~55-65), shalosh regalim, RC musaf, hallel, benching.

## Round 15: TE pages read: 60-62 (kabbalas Shabbos end, maariv start), 131-133 (motzaei zemiros, havdala), 142-144 (hoshanos), 152 (hakafos), 156-158 (YT amida+musaf). 3 background agents launched for letter-by-letter nikud vs IY -> findings_A.md (sec8 kabbalas Shabbos..leil zemiros), findings_B.md (sec8 shacharis..end), findings_C.md (sec9). Apply their certain findings via yiy.py.

## Round 15b: MRK 'סידור תפילת אליהו' (724 pp) opens in MAIN tab layout (page box (621,97), fit height (18,97), zoom [37,110,817,800] scale .75). Has 'נוסח הגר"א' footnote strip per page. Otzar page 118-121 = end of weekday amida (printed קא-קד); 150 = uva letzion. Offset: otzar page = printed+17. Shaar Naftali edition = kabbalistic commentary, not useful for nusach. NEXT: read MRK nusach-haGra strips through the whole siddur.

## Round 16-17: applied agents A (sec8 13-407) and C (sec9) certain findings in yiy.py; changed summer to 'משיב הרוח ומוריד הטל' everywhere (per AE/TE/MRK citing Biur HaGra Sefer Yetzira); removed yihyu leratzon before Elokai netzor in leil Shabbos amida per IY 227. Unsure findings left in findings_A.md / findings_C.md. TODO: vocalize hoshana 'כהושעת אדם' (sec9 note). Agents B (sec8 from shacharis) and D (sec10) pending -> findings_B.md, findings_D.md.

## Round 18-19: applied agents D (sec10) and B (sec8 408-end) certain findings in yiy.py. Unsure lines remain in findings_A/B/C/D.md (need the physical book or higher-res scans). Not yet done: vocalize 'כהושעת אדם' and 'כי אשמרה שבת' (stored as unvocalized notes); 2 kaparos versions; weekday sections (sec1-7) not letter-checked by agents; MRK nusach strips read only for otzar pages 40-44, 100-121.

## Round 20: MRK strips read for otzar pages 40-63 and 100-121; mostly confirm MR already applied. Agents E (sec1-3), F (sec4-5), G (sec6-7) launched -> findings_E/F/G.md.

## Round 21-23: vocalized kehoshata adam (IY 580) and ki eshmera; applied agents E, F, G certain findings; removed yihyu leratzon before Elokai netzor in ALL sections (IY doesn't print it; Gra per Imrei Noam). Unsure lines in findings_*.md remain. Biblical passages not letter-checked. Shir shel yom headings left.

## Round 24-25: kaparos 2 versions added; unsure nikud resolved by 2 agents from embedded 300dpi images (resolved_AB.md, resolved_CG.md) and applied mechanically in yiy.py (_res); הגשם -> kamatz per IY. Still unclear: 4 words. Otzar: user was using it himself (other book open) - don't drive it unless he says it's free. MRK strips still unread from otzar page 122 on.

## Round 26: applied findings_K (sec11, high-res) and findings_L (2nd pass sec4/sec7) via _res in yiy.py; added Nachem in sec6 mincha; tefilas haderech verse; sheva brachos order. Second-pass agents M (sec8 amidos etc.) and N (sec9/10 amidos) launched -> findings_M.md / findings_N.md; apply the same way (add to the list in round 26 loop).

## Round 27: second-pass M/N applied. LESSON: apply() replaces ALL occurrences in a file - two collateral errors found (zman cherusenu removed from vatiten lanu/kiddush; 'tovim' added in ata yatzarta) and fixed. When using apply with short consonant strings, check q.py counts first. Not second-passed at high-res: zemiros, hoshanos, hallel, sec1-3,5,6 (first pass only + unsure resolved).

## Round 28: second-pass P/Q/R applied; added zemer Baruch Hashem yom yom (Sefaria; wording checked vs IY 285, nikud not); 'lo techsar'. Agent reading MRK nusach-haGra strips in Otzar (pages 76-700) -> mrk_notes.md; process its notes: compare each with our text (most are MR already applied), add real differences to newdiffs.py.

## Round 29: MRK notes (mrk_notes.md, otzar pp.76-615) processed: havdala 2 verses removed; note on no hoshanos on Shabbos; questions added to newdiffs. Agent was resumed after a server restart for pp.616-700 (yotzros) - check mrk_notes.md tail for anything new.

## Round 30 (19 Dec) — user: "a question is only when it's doubtful what the Gra held"
- Resolved by Gra sources and applied in yiy.py round 30: Avos per Biur HaGra (Sefaria "Gra on Pirkei Avot", Vilna 1836); Baruch shepetarani b'shem umalchus; "בונה ירושלים אמן" (MR 87); Shabbos chol hamoed haftara (MR 226); Vatodi'enu; bedtime Shema psalms; note on Elokai netzor Shabbos/YT.
- Per IY (base): הב לן ונברך, kaddish derabanan, (הוא), (ורחמן), חג המצות הזה, למצחא, במקדש, בנין דכרין, אני והו after Shabbos hoshana, removed "יהי רצון שלא יבוש".
- diffs.py rewritten SHORT (old one = diffs_old.py, newdiffs.py no longer used): part A done per Gra sources, part B real questions, part C AE-vs-IY, + info. 5-6 pages.
- Literal strings appended to yiy.py must be NFD (sections are NFD); watch for meteg inside words.
- Still not typed in from IY: see last bullet of the list.
- Round 31: end of hama'avir sheina (שתרגילני...ותגמלני) singular per user's instruction 'like Azor Eliyahu' (IY plural); AE's exact wording not seen. Removed the 'שתצילני' question from the list.

## Round 32 (19 Dec) — BASE CHANGED: Azor Eliyahu is the base (user confirmed by question card)
- "Israelio / Israeli O / Israel Yo" in the user's dictated messages = AZOR ELIYAHU (not Ishei Yisrael). "isha Yisrael / issues row" = Ishei Yisrael.
- Rule now: follow AE wherever it differs; deviate only for a very good reason; list every deviation for the Rav.
- yiy.py round 32 moves all recorded AE differences to AE (helper _rx tolerates meteg/maqaf). Old IY-base list = diffs_iybase.py.
- PENDING (needs Otzar, AE): pitum haketores wording; al chet order; rest of hama'avir sheina; birkas kohanim/elu devarim removal; sections never compared to AE (Avos, benching, mila, zemiros, kiddush levana, chanuka/purim, bedtime, haderech). User offered Otzar for a full pass.
- Reverted round 31: AE (p.36-37, hashlamos p.617/תקפט) prints ויהי רצון שתרגילנו in PLURAL per Gra ms siddur; second יה"ר singular. Background tools can't scroll Otzar: user must click fit-height once.
- NB: sec1.json is NOT regenerated by make.sh — edits to sec1 persist; reverting needs a direct inverse edit.
## Round 33 (20 Dec): page-by-page AE pass. ae/PROMPT.md shared prompt; ae/part_X.md findings; ae/apply.py (text, filtered, robust to index shifts, NIKUD word-count guard); ae/struct.py part_A() etc (remove/insert/reorder). yiy.py round 33 runs both. Part A (Otzar 31-119) applied.
- Rav list (20 Dec, user): ONLY places that differ from AE, with the reason. No info sections.
- Part B (Otzar 120-191) applied: struct.part_B (benching nachmenu/vehareinu/forgot-retzei/guest, brachos, mincha refua/taanis, 49-day sefira generated, ksh al hamita order, tikun chatzos from pas, erev shabbos reorder+eruvin).
- 20 Dec: user's PRINTED AE (photo) differs from Otzar's AE edition: ויהי רצון שתרגילני in YACHID. struct.part_A2. Otzar edition is older -> other edition differences possible.
