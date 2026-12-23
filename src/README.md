# קובצי המקור של ספרי "בבהירות"

כאן נשמרים קובצי העבודה שמהם נבנות החוברות (טקסט המקור, הסקריפטים והתבניות), כדי שאפשר יהיה לחזור אליהם בעתיד: לתקן, להמשיך ולבנות מחדש. החוברות המוגמרות עצמן נמצאות בתיקייה `pdf/`.

- `torah-bebehirus/<פרשה>/` – תורה בבהירות. בפרשת שמות: `src.txt` הוא המקור, `p2.py` מייצר את פרק ב, `mark.py` מסמן את תוספת הביאור, ו־`build.py` בונה את הדף (`python3 p2.py && python3 mark.py && python3 build.py src.txt shemot.html`). `p2.py` צריך את קובץ התנ״ך המנוקד `tn.pkl`, שאינו שמור כאן מפני גודלו, ונבנה מחדש מספריית אוצריא.
- `neviim-bebehirus/` – נביאים בבהירות.
- `rashei-teivos/` – ראשי תיבות לחזרה. קובצי Word בעימוד המקורי (שני טורים, גודל 7), כפי שנשלחו בל׳ בכסלו תשפ״ז: `mikra.docx` (תנ״ך), `mishna.docx` (משנה), ארבעת חלקי השולחן ערוך (`shulchan-aruch-orach-chaim.docx`, `shulchan-aruch-yoreh-deah.docx`, `shulchan-aruch-even-haezer.docx`, `shulchan-aruch-choshen-mishpat.docx`) והתלמוד הבבלי בקובץ לכל סדר (`bavli-zeraim.docx`, `bavli-moed.docx`, `bavli-nashim.docx`, `bavli-nezikin.docx`, `bavli-kodashim.docx`, `bavli-taharot.docx`). השולחן ערוך כאן הוא בנוסח הקודם, לפני ההחלפה לנוסח שלחן ערוך השלם (פרידמן), שעדיין לא נעשתה.
- `chovos-halevavos/` – חובות הלבבות בבהירות (ההקדמה, שער הייחוד, תחילת שער ההתבוננות).
- `kuzari-bebehirus/` – הכוזרי בבהירות, המאמר הראשון (עד פסקה 60).
- `aleh-es-yerushalayim/` – הקונטרס "אעלה את ירושלים" שעומד לר' משה: קובצי ה-Word, סקריפטי הבנייה, תבניות LaTeX והקישוטים.
- `reb-moshe-kiddushin-hakldada/` – הקלדת כתב היד של ר' משה (ענפים א'–ז' בענייני קידושין).
- `birchas-hamazon/` – ברכת המזון מסודר לפי העניין (ראה README שם).
- `niggunim/` – הניגונים (ראה README שם).

התיקייה הזאת אינה מקושרת מהאתר.
- `ma-hashem-shoel/sefer/` – מה ה׳ אלקינו שואל מעמנו: דף הספר (הפתיחה וחמשת השערים מתוך מסילת ישרים), הטיוטה של שער היראה בשבעה פרקים, והקושיא שהורדה מהפתיחה.
