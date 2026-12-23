# Pesukim log – group 4 (OC 473–605)

Tools: /tmp/g4w/apply4.py (copy of apply.py that keeps the Tur's letters when the pasuk has a leading ו, can vocalize word by word ("hand") for composite/loose quotes keeping the Tur's punctuation, and does not add a ref already covered by a range on the line). Spec: /tmp/g4w/spec.txt, decisions /tmp/g4w/dec.json. Quotes taken from /tmp/oc_pes.json and also from a gershayim-aware rescan (tmp/g4/q.json) plus a pasuk scan of the lines where ״ pairing is odd.

siman | quote | ref | why
---|---|---|---
473, 486 | ויכלו / ויכולו (Kiddush) | בראשית ב, א | name of the section = first pasuk
473 | ובזרוע נטויה | דברים כו, ח | the Haggadah pasuk (also דברים ד, לד etc.)
473 | לחם עוני | דברים טז, ג | the Gemara's drasha word; pasuk spelling עֹנִי
473, 483, 486 | למעינו מים | תהלים קיד, ח | end-point of Hallel before the beracha = pasuk words
479 | הודו (zimun on Hallel, Midrash Tehillim) | תהלים קיח, א | Hallel's הודו
480 | הודו לה׳ … על נהרות בבל … כי לעולם חסדו | תהלים קלו, א; קלז, א | Hallel HaGadol
480, 481, 486 | יהללוך, נשמת (כל חי), עד עולם אתה אל, מלך מהולל | – | nusach of the berachos (Tanach hits coincidental)
486, 473 | מצה זו, מרור (זה), גאל ישראל, יעלה ויבא, והשיאנו, המוציא, רצה, עננו, ענינו, נחם, זכרנו, מי כמוך, כתוב, מגן, זמן, מלוך, ובכן (first), האל הקדוש, ותודיענו, מקרא קודש (Yaaleh veyavo), זכרון תרועה מקרא קודש (tefillah) | – | tefillah/haggadah nusach, not pasuk
488:15 | ״משה עבדך, כאמור: ובחדש הראשון … ואיל אחד״ | במדבר כח, טז; יז; יט | mussaf nusach with pesukim inside – pasuk words vocalized by hand (incl. the Tur's order עֹלָה אִשֶּׁה), "משה עבדך, כאמור" left plain
490:6 | והקרבתם עולה וגו׳ | במדבר כח, יט | Pesach mussaf; pasuk order is אשה עלה – vocalized word by word
490 | בא אל פרעה / וירא אליו / וישמע יתרו (parasha names) | שמות י, א / בראשית יח, א / שמות יח, א | name = first words of the pasuk
490:22, 490:39 | וידבר ה׳ אל משה / במדבר סיני (Pesach Sheni reading) | במדבר ט, א | the reading in בהעלותך
490:39–41 | the siman משך תורא… ; ״פסל״, ״קדש״, ״בכספא״, ״במדברא״ | – | Aramaic siman words, not pasuk; the list of openings on l.39 got refs each
490:42 | ובחמשה עשר יום וגו׳ | ויקרא כג, ו | inside "שור או כשב" (פרשת אמור), not במדבר כח, יז
492:4, 566:7 | ויהי כי הקיפו … אולי חטאו בני | איוב א, ה | split quotes, by hand; on 566:7 the opening ״ was missing (only the closing one was there) – added ״ before כי and vocalized; the Tur's ל in "למספר" kept (לְמִסְפַּר)
493:9 | שבע שבתות (second, "לשון שמיטה") | ויקרא כה, ח | ref already there as "כה, ח"
495:4 | בחודש הראשון … לא תעשו | ויקרא כג, ה–ז | three pieces, by hand (ref range already on line)
549:12 | ויהי דבר ה׳ אלי … בן אדם, כתב לך וגומר | יחזקאל כד, א–ב | two pesukim, by hand
550:2 | צום / ששון | זכריה ח, יט | words of the pasuk the Gemara asks on; ששון hand-vocalized שָׂשׂוֹן (pasuk has לְשָׂשׂוֹן)
550:5 | רצו | – | Gemara word
552:7 | ושמחת | דברים טז, יד | Chagiga 8a: ושמחת בחגך
557, 559 | והוא רחום (559:17) | – | tefillah, per guide
559 | ואתה קדוש / ובא לציון / ואני זאת בריתי / ויהי נועם / צדקתך צדק | תהלים כב, ד / ישעיה נט, כ / נט, כא / תהלים צ, יז / קיט, קמב | names = first pasuk
559:40 | דרשו / שובה (haftaros) | ישעיה נה, ו / הושע יד, ב | standard fast-day / Shabbos Shuva haftaros
561:6 | ציון מדבר היתה, ירושלים שממה | ישעיה סד, ט | Otzaria has an invisible CGJ in ירושלם – replaced with the Tur's spelling יְרוּשָׁלַיִם
566:20 | אהרן וחור תמכו בידיו | שמות יז, יב | Midrash quoting the pasuk
580:19, 601:3 | והפכתי אבלם… / כה אמר ה׳ מצא חן… הבן יקיר לי אפרים | ירמיה לא | vocalized but NO ref added: the Otzaria index numbers Jer. 31 off by one (מצא חן = ב, הבן יקיר = כ, והפכתי = יג); the refs already on the lines (לא, יב; לא, א–יט) follow the standard Hebrew numbering and were kept. Other groups: beware apply.py refs in ירמיה לא
581:4 | עלה אלי ההרה | דברים י, א | Elul = second luchos (also שמות כד, יב, same words). "משה עלה להר" – Midrash, left
581:8 | אשרי | תהלים פד, ה | first pasuk of Ashrei
581:8 | ואנחנו לא נדע | דברי הימים ב כ, יב | end of tachanun
582:18 | ובשוב רשע מרשעתו כל פשעיו … יחיה | יחזקאל יח, כז + יח, כב | two pesukim joined by the Tur; by hand (refs were there)
582:22 | ובשוב רשע מרשעתו (11 words) | יחזקאל יח, כז | ref was there; DOUBTFUL: neither יח, כז (12) nor לג, יט (9) has 11 words
582:36 | כה אמר ה׳ צבאות … ״אשר יבא עמי לחלות פני״ | זכריה ח, כ | first quote vocalized; the end quote is not the pasuk's wording – left plain (DOUBTFUL; ref range ח, כ–כב on the line)
582:37 | ובכן (first) | – | the tefillah word; "ובכן אבא אל המלך" vocalized (אסתר ד, טז)
582:54 | והיה לכם לזכרון | (במדבר י, י – already on line) | pasuk says והיו – loose, left without nikud
582:60 | מועדי ה׳ מקראי קודש | ויקרא כג, ד | contiguous there (כג, ב has אשר תקראו between)
582:75 | שלש פעמים בשנה יראה כל זכורך | דברים טז, טז | "וסמיך ליה איש כמתנת ידו" = Devarim; ref range already on line
582:76 | כברכת ה׳ אלהיך | דברים טז, יז | chagiga
585:2 | לכם / בקמה | במדבר כט, א / דברים טז, ט | words darshened; "בקומה" (אל תקרי) left plain
585:40 | אין שטן ואין פגע רע | מלכים א ה, יח | remez
585:41, 590, 591:59 | שופר, תרועה, יבבא, יליל, גנח, מלך (one word, general) | – | not one specific pasuk
590:9 | ותיבב | שופטים ה, כח | the drasha's word
591:27 / 591:28 | מלבד עולת החדש ומנחתה / …ומנחתו | במדבר כט, ו | 27 vocalized; 28 says ומנחתו – only_ref
591:29–33 | ובראשי חדשיכם | במדבר כח, יא | the mussaf pasuk (not במדבר י, י)
591:70 | חי אני … ובחימה שפוכה אמלוך עליכם | יחזקאל כ, לג | by hand; "אלהים" (for the Name read Elokim) given אֱלֹהִים; Tur's אמלוך kept
591:71 | וה׳ אלהים בשופר יתקע | זכריה ט, יד | by hand, same; ref was there
591:72 | זכרה לי אלהי לטובה | נחמיה ה, יט | also יג, לא; chose the first
597:5 | לכו אכלו מעדנים ושתו ממתקים | נחמיה ח, י (already) | pasuk says משמנים – left plain
605:7 | יושבי חשך … לבני אדם | תהלים קז, י–כא | selected pesukim (י, יד, יז, יט, כ, כא), by hand; Tur's ויצעקו kept (pasuk יט has ויזעקו) – וַיִּצְעֲקוּ
605:7 | נפש תחת נפש | שמות כא, כג | kaparos wording = pasuk words
605:5 | גבר | – | Gemara (קרא גברא), not a pasuk

Spelling: quotes vocalized with apply4 take the pasuk's spelling (e.g. נועם→נֹעַם, עולה→עֹלָה, שלש→שָׁלוֹשׁ), as apply.py does; a leading ו the Tur doesn't have was never added. No `&…;` entities in my files.
