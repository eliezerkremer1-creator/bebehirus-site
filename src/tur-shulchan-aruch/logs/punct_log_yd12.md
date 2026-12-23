# punct_log yd12 (YD 001–070)

## Punctuation / line-division fixes
- 017.txt:26 | ובצועקת – וקולה חזק כשרה; → ובצועקת וקולה חזק – כשרה; | dash stood after the subject instead of before the verdict (parallel to "ואם קולה חלוש ונמוך – פסולה")
- 042.txt:15 | ואי לא טעם בה מררה – כשהיא היה יצלנה; → ואי לא טעם בה מררה כשהיא היה – יצלנה; | "כשהיא חיה" (raw) belongs to the condition, not to "יצלנה"
- 057.txt:20 | אבל לא בבהמה גסה; @@ המשך דברי הרשב״א, שם ⏎ L אפילו היא גדולה כארי; היתה גסה יותר מארי – → אבל לא בבהמה גסה, אפילו היא גדולה כארי; @@ המשך דברי הרשב״א, שם ⏎ L היתה גסה יותר מארי – | line break: "אפילו היא גדולה כארי" ends the previous clause (larger than a wolf, even as big as a lion = like a wolf); it sat on the line of the next case
- 033.txt:70 | קרום שעלה מחמת מכה – כושט, ואינו קרום; → קרום שעלה מחמת מכה כושט – ואינו קרום; | dash split the phrase "קרום שעלה מחמת מכה בושט" (text reads כושט)
- 014.txt:61 | אסור לשתותו הואיל ⏎ L והוא בא מכלל → אסור לשתותו ⏎ L הואיל והוא בא מכלל | SA line break split "הואיל והוא"
- 018.txt:144 | ואחר כך נמצא ⏎ L והוא פגום שחיטתו כשרה → ואחר כך נמצא והוא פגום ⏎ L שחיטתו כשרה | SA line break split "נמצא והוא פגום"
- 020.txt:45 | ככרס שחט למעלה ממקום זה ⏎ L והוא הנקרא תורבץ → ככרס ⏎ L שחט למעלה ממקום זה והוא הנקרא תורבץ | SA line break: "שחט למעלה ממקום זה" opens the new din, was left at the end of the previous line
- 030.txt:33 | אם לא בצבץ המוח ⏎ L ולא יצא מהנקב בידוע → אם לא בצבץ המוח ולא יצא מהנקב ⏎ L בידוע | SA line break split the condition "לא בצבץ המוח ולא יצא מהנקב"
- 039.txt:199 | ונדחקה לדופן ⏎ L והוא סותמו ונקרא דופן → ונדחקה לדופן והוא סותמו ⏎ L ונקרא דופן | SA line break: "והוא סותמו" ends the reason, not the definition of דופן
- 044.txt:42 |  ואם נמצאת מליאה מים שמראיהם רע ⏎ L אבל לא היו עבים →  ⏎ L ואם נמצאת מליאה מים שמראיהם רע אבל לא היו עבים | SA line break split one condition ("מים שמראיהם רע אבל לא היו עבים… כשרה")
- 053.txt:38 | בקש דק ⏎ L ולא יצא הרוח ימלא → בקש דק ולא יצא הרוח ⏎ L ימלא | SA line break: "ולא יצא הרוח" belongs to the description of the case
- 063.txt:24 | טביעות עין ⏎ L והוא מכירו ודאי שהוא זה או שהיה צרור וחתום → טביעות עין והוא מכירו ודאי שהוא זה ⏎ L או שהיה צרור וחתום | SA line break: "והוא מכירו ודאי שהוא זה" explains טביעות עין
- 069.txt:150 | נתייבש דמו בתוכו ⏎ L ולא יצא עוד על ידי מליחה ואין → נתייבש דמו בתוכו ולא יצא עוד על ידי מליחה ⏎ L ואין | SA line break split "נתייבש דמו… ולא יצא עוד"

## "text" fixes (wrongly opened abbreviations)
- 054.txt:28 | שיש בהן מוח יש אומרים מכאן ⏎ L ויש אומרים מכאן וכל אחת → שיש בהן מוח י״א מכאן וי״א מכאן וכל אחת | "י״א מכאן וי״א מכאן" = eleven on each side, was opened as "יש אומרים" (and the line was split there); restored as in source SA
- 054.txt:28 | או יש אומרים מצד זה ואחד מצד השני → או י״א מצד זה ואחד מצד השני | "י״א" = eleven, was opened as "יש אומרים"
- 008.txt:18 | (מרדכי בשם ראש חודש) → (מרדכי בשם רבינו חננאל) | ר״ח in a source ref = רבינו חננאל, was opened as "ראש חודש"
- 036.txt:131 | והגה״מ בשם ראש חודש) → והגה״מ בשם רבינו חננאל) | ר״ח = רבינו חננאל, not "ראש חודש"
- 045.txt:17 | (טור בשם ראש חודש  → (טור בשם רבינו חננאל  | ר״ח = רבינו חננאל (so in the Tur itself), not "ראש חודש"
- 024.txt:191 | סימן רשות הרבים) → סימן ר״ה) | ר״ה here is a siman number (205) in a ref to פסקי מהרא״י, was opened as "רשות הרבים"
- 028.txt:226 | דף פרק ח ע״ב → דף פ״ח ע״ב | פ״ח here is a daf number (88b), was opened as "פרק ח"
- 067.txt:58 | כלל אחד וכל בו → כלל א׳ וכל בו | "כלל א׳" is a klal number in a ref, restored
- 069.txt:139 | ואו״ה כלל אחד וי׳ → ואו״ה כלל א׳ וי׳ | "כלל א׳ וי׳" – klal numbers in a ref, restored
- 069.txt:142 | (שם דין אחד ובמרדכי) → (שם דין א׳ ובמרדכי) | "דין א׳" is a din number in a ref, restored

## Left as is (doubtful / not punctuation)
- 023.txt:47–48 "ושהה – / למות מוטב שיכנה על ראשה, ממה שיחזור וישחוט" – "למות" may belong differently; left.
- 024.txt:19 "לא באיזמל כל שהוא – והוליך והביא" – source text itself unclear ("לא"/"או"); left.
- 020.txt SA (א) "והיינו שייר בחיטי / והוא שבסוף הקנה…", 055.txt SA "…פרק שני / והוא הנקרא שוק", 065.txt SA "…אסור מן התורה / והוא הפושט בכל הירך" – automatic split before "והוא"; tolerable, left.
- Source-text typos seen (not touched, words may not be changed): 014:20 "וכשנשאר מת שיצא"; 018:85 "ואחד השחיטה"; 028:78 "ואחר כך היה" (חיה); 029:11,13 "להיות" (לחיות); 033:14 "מהח"; 033:70 "כושט" (בושט); 039:80 "כותם" (סותם); 042:15 "היה" (חיה); 046:7 "הלב טהור" (חלב); 056:60 "ברב אלפס" (כרב); 064:14 "בן ה׳… הי" (ח׳, חי); 064:74–75,109 "הלב" (חלב); 065:64 "בץ" (בין); 066:5 "והיה בכלל" (וחיה); 067:13 "הרוצח" (הרוצה); 067:41 "להצמיח" (להצמית); 069:19,42 "המלה/במלה" (מלח); 069:85 "אסור אלא" ; 070:33 "מלהלוחית".
- 057.txt Tur "במה דברים אמורים – כשהוא שותק" – source Tur reads "כשהיא"; an earlier pass changed the word; not touched.

## No punctuation at all
- All #SA blocks of 001–070 (S/L/R lines carry only the source's own periods/colons; no added punctuation).
- 065.txt lines 88–136 (סדר הניקור מבעל העיטור) – Tur text with no punctuation.
