# משנה בבהירות – מסכת מגילה

- `megillah-perek1.html` – הדף המלא של פרק א (רקע כללי למסכת ומשניות א–יא), כפי שהוא ב-Artifact.
- `index.m1only.html` – הדף של משנה א לבדה, כפי שאליעזר עבר עליו ואישר. ממנו נלקחים העיצוב ומשנה א.
- `build_perek1.py` – בונה את הדף המלא: לוקח את העיצוב ואת משנה א מ-`index.m1only.html`, מוסיף את הרקע הכללי, את הקשר שלפני הפרק ולפני כל משנה ואת משניות ב–יא, ובודק כל ציטוט וכל פסוק מול ספריית אוצריא.
  הרצה מתוך התיקייה הזאת: `python3 build_perek1.py <תיקיית otzaria-library>`. הפלט: `index.html.new`.

הכללים של הספר נמצאים במיומנות `mishnah-bebehirus`.

- `make_pdf.py` – בונה את דף ההדפסה (A4, שני טורים, כל משנה מתחילה בעמוד חדש): `python3 make_pdf.py <תיקיית הגופנים>` יוצר `print.html` מתוך `index.html`, ו-Chrome מדפיס אותו ל-PDF (`google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=out.pdf print.html`). הגופנים (Frank Ruhl Libre, David Libre) ממאגר google/fonts.

- מילות המשנה (בגוף ובדיבור המתחיל) בגופן "כתר" (Keter YG, מפרויקט Culmus, רישיון חופשי): `KeterYG-Bold.ttf` ו-`KeterYG-Medium.ttf`. הגופנים אינם שמורים כאן; בדף האינטרנט הם מצורפים ל-Artifact בתיקיית `fonts/`, ולהדפסה הם צריכים להיות בתיקיית הגופנים.

- `fit_pdf.py` – בונה את ה-PDF ומצמצם מעט את האות במשנה שהעמוד האחרון שלה מחזיק רק שורות בודדות: `python3 fit_pdf.py <תיקיית הגופנים> <out.pdf>` (קורא ל-`make_pdf.py` ול-Chrome בעצמו).
