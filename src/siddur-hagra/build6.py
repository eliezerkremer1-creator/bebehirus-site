import json,re,unicodedata as u,sys
sys.path.insert(0,'/home/claude/siddur')
from pas import verses
N=lambda s:u.normalize('NFD',s)
L=N(open("/tmp/Otzaria_otzaria-library/MoreBooks/ספרים/אוצריא/סדר התפילה/סידור/סידור אשכנז.txt",encoding='utf8').read()).split('\n')
g=lambda i:re.sub(r'<[^>]+>','',L[i-1]).strip()
def sub(pat,rep,s):
    r=re.subn(N(pat),N(rep),s); assert r[1]>=1,(pat); return r[0]
def P(ref): return ' '.join(N(x).replace('ׇ','ָ').replace('׃',':') for x in verses(ref))
S=[]; T=lambda x:S.append(('t',x)); note=lambda x:S.append(('note',x)); title=lambda x:S.append(('title',x)); h=lambda x:S.append(('h',x)); ps=lambda x:S.append(('pasuk',x)); big=lambda x:S.append(('big',x)); sm=lambda x:S.append(('small',x))
def kad(a,b,c,d,e,extra=()):
    T(sub('יִתְגַּדַּל וְיִתְקַדַּשׁ','יִתְגַּדֵּל וְיִתְקַדֵּשׁ',g(a)).replace(N(' (אָמֵן)'),'')+' '+sub('כִרְעוּתֵהּ','כִּרְעוּתֵהּ',g(b)))
    T(g(c)+'. '+re.sub(N(r' וְיִתְהַלָּל'),'',g(d))+' '+g(e))
    for x in extra: T(g(x))
s4=[tuple(x) for x in json.load(open('sec4.json'))]
i0=s4.index(('title','שמונה עשרה'))
SE=s4[i0:]
def cut(lst,start_h,end_h):
    a=lst.index(('h',start_h)); b=lst.index(('h',end_h)); return lst[:a]+lst[b:]
SR=g(830)
def se(kind):
    x=list(SE)
    if kind=='maariv':
        x=cut(x,'קדושה','קדושת השם')
        x=[e for e in x if not (e[0]=='note' and e[1].startswith('למנחה'))]
        k=x.index(('h','דעת'))+1
        x[k:k]=[('note','במוצאי שבת ויום טוב:'),('t',g(1001))]
        x=[e for e in x if not (e[0]=='note' and e[1].startswith('במוצאי שבת ובמוצאי'))]
        a=x.index(('note','כשהחזן אומר מודים אומרים הקהל:')); del x[a:a+2]
    else:
        x=[e for e in x if not (e[0]=='note' and e[1].startswith('במוצאי שבת ובמוצאי'))]
        x=[(t,v.replace('למנחה: ','') if t=='note' and v.startswith('למנחה') else v) for t,v in x]
    if kind=='maariv':
        x=[e for e in x if not (e[0]=='note' and e[1].startswith('בתענית צבור'))]
        x=[e for e in x if not (e[0]=='small' and e[1].startswith(N('עֲנֵנוּ')))]
    a=x.index(('h','ברכת כהנים')); b=x.index(('h','שים שלום'))
    if kind=='mincha':
        x[a:b+1]=[('h','שלום'),('note','בתענית צבור אומר הש"ץ בחזרה "אלהינו ואלהי אבותינו ברכנו" ו"שים שלום" כבשחרית:')]
    else:
        x[a:b+1]=[('h','שלום')]
    k=b+1-(b-a+1)+len(x[a:a+ (2 if kind=='mincha' else 1)])
    # replace sim shalom text (first 't' after heading)
    j=x.index(('h','שלום'))+ (2 if kind=='mincha' else 1)
    x[j]=('t',SR)
    return x
title('תפלת מנחה')
note('קודם מנחה יש נוהגים לומר פרשת התמיד ופטום הקטורת (עמ׳ קרבנות):')
h('אשרי'); T(g(580))
h('חצי קדיש'); kad(507,508,509,510,511)
S+=[e for e in se('mincha') if e!=('title','שמונה עשרה')]
note('אחר התפלה בימים שאומרים תחנון, נופל על פניו ואומר "רחום וחנון" (עמ׳ תחנון) בלא "והוא רחום". בעשרת ימי תשובה ובתענית צבור אומרים "אבינו מלכנו":')
h('קדיש שלם'); kad(597,598,599,600,601,(602,603,604))
h('עלינו')
T(sub('וּמוֹשַׁב יְקָרוֹ בַּשָּׁמַֽיִם','וְכִסֵּא כְבוֹדוֹ בַּשָּׁמַֽיִם',g(606)))
t=g(607); T(t[:t.find(N('וְנֶאֱמַר'))].strip())
h('קדיש יתום'); kad(609,610,611,612,613,(614,615))
title('תפלת ערבית')
note('לדעת הגר"א מתחילים "והוא רחום", ואין אומרים קודם לכן פסוקים ולא חצי קדיש (מעשה רב סי׳ סו):')
T(g(931))
note('החזן:'); T(g(934)); note('הקהל והחזן:'); T(g(936))
h('ברכות קריאת שמע'); T(g(939)); T(g(941))
note('יחיד אומר:'); T(g(944)); big(g(945)); note('ואומר בלחש:'); T(g(947))
ps(P('Deuteronomy 6:5-9')); ps(P('Deuteronomy 11:13-21')); T(P('Numbers 15:37-41')+' '+N('אֱמֶת:'))
note('הש"ץ חוזר ואומר "ה׳ אלהיכם אמת". ולדעת הגר"א לא יאמר הש"ץ:')
T(g(957)); big(g(958).split(':')[0]+':'); T(g(958).split(':',1)[1].strip()); T(g(959))
t=g(962); k=t.find(N('בָּרוּךְ אַתָּה'))
T(t[:k].strip()); note('בחול:'); T(t[k:])
note('בשבת ויום טוב:'); T(N('וּפְרוֹשׂ עָלֵינוּ סֻכַּת שְׁלוֹמֶךָ. בָּרוּךְ אַתָּה יְהֹוָה הַפּוֹרֵשׂ סֻכַּת שָׁלוֹם עָלֵינוּ וְעַל כָּל עַמּוֹ יִשְׂרָאֵל וְעַל יְרוּשָׁלָיִם:'))
note('פסוקים אלו ("ברוך ה׳ לעולם" עד "תמיד ימלוך"), לדעת הגר"א יותר נכון שלא לאומרם, וכן נוהגין בארץ ישראל (מעשה רב סי׳ סז):')
sm('['+g(965)+' '+g(966)+']')
h('חצי קדיש'); kad(969,970,971,972,973)
S+=[e for e in se('maariv') if e!=('title','שמונה עשרה')]
h('קדיש שלם'); kad(597,598,599,600,601,(602,603,604))
h('עלינו')
T(sub('וּמוֹשַׁב יְקָרוֹ בַּשָּׁמַֽיִם','וְכִסֵּא כְבוֹדוֹ בַּשָּׁמַֽיִם',g(606)))
T(t2:=g(607)[:g(607).find(N('וְנֶאֱמַר'))].strip())
h('קדיש יתום'); kad(609,610,611,612,613,(614,615))
json.dump(S,open('sec6.json','w'),ensure_ascii=False); print(len(S))
