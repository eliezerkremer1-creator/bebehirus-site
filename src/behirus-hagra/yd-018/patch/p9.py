# עמוד 9: דיבור הגר"א "(ליקוט) שיעור וכולי" במלואו
from snip import render
GCSS = """
#w p{margin:0 0 3pt;font-family:Frank,David;font-weight:500;font-size:12.59pt;line-height:20.6pt;text-align:justify}
b.d{color:#1f4e5f;font-weight:700}
b.c{color:#8a3a1c;font-weight:700}
sup{font-size:9.49pt;font-weight:700;color:#b0412b;line-height:0;vertical-align:4pt}
"""
def paras(full=True):
    p1 = ('<p><b class="d">(ליקוט) שיעור וכולי.</b> והרא"ה<sup>6</sup> פירש <b class="c">"חגירת הצפורן"</b>, פירוש שתרגיש הצפורן, כמו (שמואל ב\' כ"ב)<sup>7</sup> '
          '<b class="c">"ויחגרו ממסגרותם"</b>. ולפי זה אין ראיה מסאסאה, דאף סאסאה מרגשת הצפורן, ופסק '
          + ('כרב חסדא. ועיין סעיף ד\'. ודעתי להחמיר יותר מהרשב"א<sup>8</sup> (עד כאן):</p>' if full else '... (המשך הדיבור לעיל)</p>'))
    p2 = '<p><b class="d">ובלבד וכולי.</b> דאוגרת קרינן לה, וכשמה שתאגור שום דבר, לאפוקי שאינה אוגרת כלום, זהו <b class="c">"דמיא לסאסאה"</b> שאמרו שם<sup>5</sup>:</p>'
    p3 = '<p><b class="d">אפילו וכולי.</b> מהא דרב אחא בר יעקב<sup>5</sup>:</p>'
    return p1 + p2 + p3
if __name__ == '__main__':
    print('old', render(paras(False), 500, 'g9_old.pdf', GCSS))
    print('new', render(paras(True), 500, 'g9_new.pdf', GCSS))
