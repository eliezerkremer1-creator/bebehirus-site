from weasyprint import HTML
import os
MAS=os.environ.get("RIF_MAS","מסכת ברכות"); PRK=os.environ.get("RIF_PRK","פרק ראשון · מאימתי")

FRAME = """
<svg class="frame" viewBox="0 0 170 257" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
 <rect x="2" y="2" width="166" height="253" fill="none" stroke="#1a2a4a" stroke-width="1.6"/>
 <rect x="5" y="5" width="160" height="247" fill="none" stroke="#1a2a4a" stroke-width=".5"/>
 <rect x="8" y="8" width="154" height="241" fill="none" stroke="#9a7b2f" stroke-width=".4" stroke-dasharray="1.2 1"/>
 <g fill="#9a7b2f">
  <path d="M2 2 h14 a12 12 0 0 1 -12 12 v-12z"/><path d="M168 2 h-14 a12 12 0 0 0 12 12 v-12z"/>
  <path d="M2 255 h14 a12 12 0 0 0 -12 -12 v12z"/><path d="M168 255 h-14 a12 12 0 0 1 12 -12 v12z"/>
 </g>
</svg>"""

ORN = """<svg class="orn" viewBox="0 0 120 14" xmlns="http://www.w3.org/2000/svg">
 <path d="M2 7 C 25 7, 35 1, 52 7 C 35 13, 25 7, 2 7Z M118 7 C 95 7, 85 1, 68 7 C 85 13, 95 7, 118 7Z" fill="#9a7b2f"/>
 <circle cx="60" cy="7" r="3.2" fill="#1a2a4a"/><circle cx="60" cy="7" r="5.5" fill="none" stroke="#9a7b2f" stroke-width=".8"/>
</svg>"""

CSS = """
@page { size: A4; margin: 20mm; }
html { direction: rtl; }
body { margin: 0; font-family: 'Frank Ruhl Libre'; color: #1a2a4a; }
.pg { position: relative; width: 170mm; height: 257mm; }
.frame { position: absolute; inset: 0; width: 170mm; height: 257mm; }
.in { position: absolute; left: 14mm; width: 142mm;  text-align: center; }
.in > div, .in > svg { margin-left: auto; margin-right: auto; }
.orn { display: block; }
.orn { width: 70mm; height: 8mm; margin: 6mm auto; }
.bs { font-size: 11pt; position: absolute; top: 12mm; right: 14mm; }
.t1 { font-size: 66pt; font-weight: 900; letter-spacing: 2pt; line-height: 1; }
.t1b { font-size: 24pt; font-weight: 700; color: #9a7b2f; letter-spacing: 3pt; margin-top: 2mm; }
.t2 { font-size: 21pt; font-weight: 700; margin-top: 4mm; }
.t3 { font-size: 34pt; font-weight: 700; margin-top: 10mm; }
.t4 { font-size: 22pt; font-weight: 700; margin-top: 2mm; color: #9a7b2f; }
.sub { font-size: 13.5pt; line-height: 1.8; margin-top: 4mm; }
.q { font-size: 15.5pt; line-height: 1.95; text-align: justify; text-align-last: center; }
.qh { font-size: 20pt; font-weight: 700; margin-bottom: 4mm; }
.src { font-size: 12pt; font-weight: 700; margin-top: 5mm; }
.big { font-weight: 900; font-size: 17pt; }
"""

front = f"""<div class="pg">{FRAME}<div class="bs">בס"ד</div><div style="position:absolute;top:22mm;left:0;width:170mm;text-align:center;font-size:15pt;font-weight:700;color:#9a7b2f;letter-spacing:.6pt">״וְשָׁמְרוּ דֶּרֶךְ ה׳״</div><div class="in" style="top:38mm">
<div class="t2">הלכות רב אלפס</div>
{ORN}
<div class="t1">רי״ף</div>
<div class="t1b">בבהירות</div>
{ORN}
<div class="t3">{MAS}</div>
<div class="t4">{PRK}</div>
{ORN}
<div class="sub">מסודר לפי העניין<br>עם פירוש רש"י<br>הגהות מלשון הרמב"ם, הרא"ש והטור<br>במקום שחולקים על הרי"ף, ולהלכה מן השולחן ערוך והרמ"א<br>ומראה מקומות לשולחן ערוך ולרמב"ם</div>
</div>""" + ('''<div style="position:absolute;bottom:10mm;left:0;width:170mm;text-align:center"><div style="display:inline-block;position:relative;border:.5pt solid #9a7b2f;padding:1.1mm"><div style="border:1.3pt solid #1a2a4a;padding:.9mm"><div style="border:.5pt solid #9a7b2f;padding:2.6mm 9mm 2.4mm 9mm;background:#fbf6ea"><span style="color:#9a7b2f;font-size:12pt;vertical-align:middle">❖</span><span style="font-size:18pt;font-weight:700;color:#1a2a4a;margin:0 4mm;vertical-align:middle">לכבוד מורנו הרב שליט״א</span><span style="color:#9a7b2f;font-size:12pt;vertical-align:middle">❖</span></div></div><div style="position:absolute;width:2.6mm;height:2.6mm;background:#9a7b2f;transform:rotate(45deg);top:-1.6mm;right:-1.6mm"></div><div style="position:absolute;width:2.6mm;height:2.6mm;background:#9a7b2f;transform:rotate(45deg);top:-1.6mm;left:-1.6mm"></div><div style="position:absolute;width:2.6mm;height:2.6mm;background:#9a7b2f;transform:rotate(45deg);bottom:-1.6mm;right:-1.6mm"></div><div style="position:absolute;width:2.6mm;height:2.6mm;background:#9a7b2f;transform:rotate(45deg);bottom:-1.6mm;left:-1.6mm"></div></div></div>''' if os.environ.get("RIF_SPECIAL") else "") + """</div>"""

back = f"""<div class="pg">{FRAME}<div class="in" style="top:62mm; left:25mm; width:120mm">
<div class="qh">מסדר לימודו של הגר"א</div>
{ORN}
<div class="q">״ללמוד אחר התפלה תיכף ג' שעות בלי הפסק. ללמוד פרק משניות ולחזור היטב. <span class="big">ללמוד רב אלפס בכל יום ולחזור היטב.</span> ספרי מוסר כמה פעמים בכל יום. ללמוד מקרא ואגדות ומדרשים. [נוסחה אחרת: ללמוד זוהר בכל יום] ללמוד גמרא שני דפין בכל יום עם פירש"י ולחזור היטב. ללמוד ש"ע א"ח ולחזור היטב בכל יום ויום. ללמוד מסכתא על פה. ללמוד בטלית ותפלין של רש"י ז"ל דוקא. ללמוד הלכות רגל ברגל״</div>
<div class="src">(מעשה רב, סימן ס')</div>
{ORN}
</div></div>"""

info = f"""<div class="pg"><div class="in" style="top:190mm">
<div style="font-size:13pt; line-height:1.9">להערות, תיקונים והארות<br>ניתן לפנות בדוא"ל:</div>
<div style="font-size:14pt; font-weight:700; direction:ltr; margin-top:2mm">eliezerkremer1@gmail.com</div>
</div></div>"""

for name, body in (("cover_front.pdf", front), ("cover_back.pdf", back), ("cover_info.pdf", info)):
    HTML(string=f"<html dir='rtl' lang='he'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>").write_pdf(name)
print("ok")
