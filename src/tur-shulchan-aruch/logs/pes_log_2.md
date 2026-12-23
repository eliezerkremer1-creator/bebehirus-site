# Pesukim log – group 2 (sh/243–344, oc/345–360)

siman | quote | ref | why
---|---|---|---
263 | זכור / שמור | שמות כ, ח / דברים ה, יב | the two lights "against" the words of the two dibros – one-word quotes of a specific pasuk
267 | והוא רחום | תהלים עח, לח | Friday-night Maariv: here it is the pasuk said before ברכו (not the long Mon/Thu tefillah) – vocalized. DOUBTFUL vs. guide example
267 | ישמחו השמים ותגל הארץ | דברי הימים א טז, לא | identical in תהלים צו, יא; chose Divrei HaYamim because it goes on "ויאמרו בגוים ה׳ מלך" (malchus beracha). DOUBTFUL
267 | המולך, ופרוס, ובצל כנפיך תסתירנו…, כי אל שומרנו… | – | nusach of the berachos, not pasuk
268 | ויכולו (all, as name of the section) | בראשית ב, א | name = first pasuk, vocalized וַיְכֻלּוּ
268:16 | אל תקרי ״ויכולו״ אלא ״ויכלו״ | – | second word is the drasha reading, not the pasuk: hand-vocalized וַיְכַלּוּ so the contrast is visible; no ref
268:10, 268:12 | ויכולו וגו׳, ויכל אלהים / ויברך אלהים את יום השביעי ויקדש אותו | בראשית ב, א–ג | pesukim inside the nusach of אתה קדשת (no ״ ״ of their own) – vocalized by hand inside the nusach quote
268:18 | וכן כתוב בתורתך ויכולו / וברכתו | – | nusach, left
271:66 | וזכרת… וגו׳, על כן צוך… וגו׳ | דברים ה, טו | two pieces of one pasuk, vocalized by hand (apply.py can't do split quotes)
281 | להיות לכם לאלהים | במדבר טו, מא | end of the Musaf kedusha = words of the pasuk (also in ויקרא כב, לג; כה, לח – chose the Shema pasuk the kedusha quotes)
281 | פעמים, נשמת, ברכו, ברוך שאמר, ישתבח, ממקומך… | – | tefillah names/nusach
281 | אתה הראת | דברים ד, לה | the pasuk said before kriyas haTorah
284 | מזמור הבו לה׳ בני אלים | תהלים כט, א | Tur skips "לדוד" – hand-vocalized the words the Tur has
284 | רחם, שמחנו, מגן דוד | – | names of haftara berachos
285 | עטרות ודיבון | במדבר לב, ג | the Gemara's example pasuk; line 7 "אפילו עטרות ודיבון" (Gemara dibbur) – only ref
285 | ראובן ושמעון | – | generic "pesukim of names", no one pasuk meant
286 | בבקר (in nesachim) | – | not clear which pasuk; left
292 | אשרי | תהלים פד, ה | the word אשרי is the first pasuk of the section (פד, ה), not קמה, א. DOUBTFUL vs. guide's note "אשרי = תהלים קמה"
292 | מי כעמך ישראל גוי אחד בארץ | דברי הימים א יז, כא | Tur's wording (minus the ו) = Divrei HaYamim; שמואל ב ז, כג has כְּיִשְׂרָאֵל. Hand-vocalized without adding the ו
292 | צדקתך (alone, three times) | – | name of a group of three pesukim, order differs by minhag – no single pasuk; the three are quoted separately on lines 37–38 and got refs
294 | הביננו, חונן הדעת, טעה, שומע תפלה, יעלה ויבא, עננו, מודים | – | tefillah names / Tur's words
295 | ויהי נועם | תהלים צ, יז | name = first pasuk
295 | יפתח ה׳ לך את אוצרו הטוב | דברים כח, יב | hand-vocalized (apply.py NOMATCH because of joined word in the index)
297 | תחת הסרפד יעלה הדס | ישעיה נה, יג | apply added the pasuk's ו (וְתַחַת); removed so the Tur's word stays
299 | נח מצא חן בעיני ה׳ | בראשית ו, ח | same – removed added ו (וְנֹחַ → נֹחַ)
299 | ויהי דויד בכל דרכיו משכיל וה׳ עמו | שמואל א יח, יד | Tur has בכל (pasuk לכל) – hand-vocalized keeping בְּכָל
299 | ה׳ צבאות עמנו וגו׳ | תהלים מו, ח | same words in מו, יב; took the first
299:13–14 | ה׳ הפיר עצת גוים / עוצו עצה ותופר / רבות מחשבות… / כי ה׳ צבאות יעץ… / וחנותי… | תהלים לג, י; ישעיה ח, י; משלי יט, כא; ישעיה יד, כז; שמות לג, יט | pesukim in ׳ ׳ inside the havdala nusach – hand-vocalized, kept ׳ ׳
299 | והביננו, ולמדנו, החל עלינו… | – | nusach
306 | ששת ימים תעבוד ועשית כל מלאכתך | שמות כ, ט | identical in דברים ה, יג; the Mechilta drasha is on Yisro
307 | הלויני / השאילני | – | not pasuk

Tool note: pes.voc output contained HTML entities (&thinsp;, &nbsp;) from the Otzaria text (e.g. after ה׳, לְךָ, end of pasuk). Cleaned in my files. Other groups should check: grep '&thinsp;\|&nbsp;' data/.

## Rescan (gershayim-aware extractor)
292:6 | ואני תפלתי לך ה׳ | תהלים סט, יד | missed by naive pairing (הקב״ה before it) – applied
299:17 | הנה אל ישועתי אבטח… | ישעיה יב, ב | pasuk in ׳ ׳ at the end of the havdala nusach – hand-vocalized
299:16 | כן ה׳ אלהינו אל יעזבנו ואל יטשנו | – | nusach paraphrase of מלכים א ח, נז – left
