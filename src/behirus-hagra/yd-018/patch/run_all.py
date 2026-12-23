# מריץ את כל התיקונים על הקונטרס הישן (old18.pdf) ויוצר את new18.pdf
import fitz, subprocess
for s in ['p9.py','page9.py','page8.py','page47.py']: subprocess.run(['python3','-W','ignore',s],check=True)
src=fitz.open('/home/claude/yd18/old18.pdf'); rep={7:'page8.pdf',8:'page9.pdf',46:'page47.pdf'}
out=fitz.open()
for i in range(len(src)):
    if i in rep: out.insert_pdf(fitz.open(rep[i]))
    else: out.insert_pdf(src,from_page=i,to_page=i)
out.save('stage1.pdf')
from notes import patch
edits={ # עמוד: (y עליון, y תחתון, y של השורה הבאה, הנוסח החדש או None למחיקה, קצה ימני, מספר שורות)
 4:[(336.8,347.4,352.8,None,552.5,1)],
 16:[(623.2,651.2,656.6,'על הלכה ט"ז. בהגהה זו נזכר רק התנאי ⟨דקיימא ארישא דסכינא⟩ (ובהבאה – סמוך לקתא), ולא הדין שאם מצא הפגימה אחר שחיטה פסולה.',544.3,2),
     (216.1,242.4,245.8,'במרדכי נאמר "מדברי מורי נ"ע"; בכל בו (להלן) הובאו הדברים בשם "הרי"ף".',544.3,2)],
 17:[(312.8,323.4,328.8,None,544.3,1)],
 21:[(519.1,529.7,532.3,'(ושאר פוסקים, כמו שמביא הבית יוסף בסימן ו\').',544.3,1)],
 33:[(519.8,530.4,533.0,'סוף הדיבור אינו לפנינו. דברי תשובת הרא"ש שהוא מעתיק הושמטו, ראה לעיל באות כ"ב.',552.5,1)],
 42:[(282.8,293.4,298.8,None,544.3,1)],
}
pages={}
for pg,lst in edits.items():
    one=fitz.open(); one.insert_pdf(fitz.open('stage1.pdf'),from_page=pg-1,to_page=pg-1); one.save(f'pg{pg}_0.pdf'); path=f'pg{pg}_0.pdf'
    for i,(a,b,c,t,rx,nol) in enumerate(lst):
        outp=f'pg{pg}_{i+1}.pdf'; patch(path,0,a,b,c,t,outp,right_x=rx,tag=f'n{pg}_',n_old_lines=nol); path=outp
    pages[pg]=path
s1=fitz.open('stage1.pdf'); out=fitz.open()
for i in range(len(s1)):
    if i+1 in pages: out.insert_pdf(fitz.open(pages[i+1]))
    else: out.insert_pdf(s1,from_page=i,to_page=i)
out.save('/home/claude/yd18/new18.pdf',garbage=3,deflate=True); print('new18.pdf', len(out))
