# השלמות מאזור אליהו שעדיין חסרו (הטקסט מתוך רשימות ההשוואה ae/part_*.md)
import json,re
from verify_ae import cl,cs
def load(i): return json.load(open(f'sec{i}.json'))
def save(i,D): json.dump(D,open(f'sec{i}.json','w'),ensure_ascii=False)
L=[l.strip() for P in 'ABCD' for l in open(f'ae/part_{P}.md') if l.startswith('MISSING')]
def line(k): return next(l for l in L if k in l).split('|')
def find(D,p,start=0): return next((n for n in range(start,len(D)) if isinstance(D[n][1],str) and cl(p) in cl(D[n][1])),None)
def has(D,p): return find(D,p) is not None
# 1. הביננו – בסוף שמונה עשרה של חול
D=load(4)
if not has(D,'הביננו יהוה אלהינו'):
    t=line('הֲבִינֵנוּ יְהֹוָה')[3].strip(); note,txt=[x.strip() for x in t.split(' / ',1)]
    n=find(D,'שיבנה בית המקדש'); D[n+1:n+1]=[['h','הביננו'],['note',note],['small',txt]]; save(4,D)
D=load(9)
# 2. עירוב תבשילין בלשון שמבין, והדלקת נרות ליום טוב
if not has(D,'יהא מתר לנו לאפות'):
    n=find(D,'בדין יהא שרא לן')
    a=line('יְהֵא מֻתָּר לָנוּ')[3]; m=re.match(r'\s*"(.*?)"\s*(.*)',a)
    b=line('הדלקת נרות ליום טוב')[3]; bm=re.search(r'בָּרוּךְ.*?יוֹם טוֹב\.',b); nt=b.split('note:')[1].strip()
    D[n+1:n+1]=[['note',m.group(1)],['t',m.group(2).strip()],['h','הדלקת נרות ליום טוב'],['t',bm.group(0)],['note',nt]]
# 3. כשיוצאין מן הסוכה
if not has(D,'בסכת עורו של לויתן'):
    a=line('עוֹרוֹ שֶׁל לִוְיָתָן')[3]
    n=next(k for k,e in enumerate(D) if e[0] in('h','title') and e[1]=='סדר שמיני עצרת')
    D[n+1:n+1]=[['note','כשיוצאין מן הסוכה אומרים:'],['t','יְהִי רָצוֹן שֶׁנִּזְכֶּה לְשָׁנָה הַבָּאָה לֵישֵׁב בְּסֻכַּת עוֹרוֹ שֶׁל לִוְיָתָן.']]
# 4. רשות לתפלת טל ולתפלת גשם
for key,anchor in (('בְּדַעְתּוֹ אַבִּיעָה','טל תן לרצות ארצך'),('אַף־בְּרִי אֻתַּת','זכור אב נמשך אחריך')):
    if has(D,cs(key)): continue
    parts=[p.strip() for p in line(key)[3].split(' / ')]
    i=next(k for k,p in enumerate(parts) if p.startswith('"הש"ץ'))
    s1=' '.join(parts[:i]); s2=' '.join(p for p in parts[i+1:] if not p.startswith('"('))
    n=find(D,anchor)
    D[n:n]=[['t',s1],['note','הש"ץ ממשיך "ברוך אתה" עד "רב להושיע":'],['t',re.sub(r'\s*UNCLEAR.*$','',s2)]]
save(9,D)
# 6. "כל מקדש" – מסתיים "אהבת תמים" כאזור אליהו; הבית הנוסף (שבאזור אליהו רק בהערה) הוסר
D=load(8)
n=find(D,'קדשם במצותיך')
if n is not None and D[n][1].lstrip().startswith('['):
    m=n
    while not D[m][1].rstrip().endswith(']'): m+=1
    a=n-1 if cl('ישראל תשועת עולמים') in cl(D[n-1][1]) else n
    del D[a:m+1]
save(8,D)
# הרשות ("בדעתו", "אף ברי") נאמרת בתוך ברכת אבות וגבורות – לפני ההוראה ו"אלהינו ואלהי אבותינו"
D=load(9)
for q in ('בדעתו אביעה','אף ברי אתת'):
    n=find(D,q)
    if n and D[n-1][0]=='t' and cl(D[n-1][1])==cl('אלהינו ואלהי אבותינו') and D[n-2][0]=='note':
        blk=D[n:n+3]; del D[n:n+3]; D[n-2:n-2]=blk
save(9,D)
