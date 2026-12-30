# משנה בבהירות – שאר סדר מועד (אחרי מגילה)
אותו מהלך של מגילה (ראה ../megillah-rav/README.md). הכלים כלליים, ולכל מסכת קובץ נתונים אחד: tools/data_<slug>.py
(DARK = הכהה ברע״ב, GUF = הביאור למעלה, MOVE/MREFS = מראי מקומות, FIX/MFIX = טעויות הקלדה במקור, PSK = פסוקי הפרק).
הטקסטים: מאגר Sivan22/otzaria-library, OraytaToOtzaria/ספרים (משנה/מועד, מפרשי משנה/ברטנורא) אל src/<slug>_mish.txt ו-src/<slug>_rav.txt.
בנייה: pesukim.py <slug>; build.py <slug>; layout.py <slug> (בוחר גודל לכל פרק, מדפיס, מחבר, ובודק שהרע״ב, הביאור והפסוקים שלמים).
מוכן: mk (מועד קטן), chagiga (חגיגה), taanis (תענית), rh (ראש השנה), beitza (ביצה), sukka (סוכה), yoma (יומא), shekalim (שקלים), pesachim (פסחים). עוד לא נעשו: eruvin, shabbos.
שלוש בדיקות לכל מסכת לפני מסירה (בקשת אליעזר, כ״א טבת תשפ״ז): review.py <slug> (שלמות הרע״ב, הפסוקים, הכהה בביאור, חזרות); review.py <slug> L (קריאת כל הבהיר: האם נשאר בו פירוש); dump.py <slug> (קריאת הגוף מתחילתו ועד סופו).
