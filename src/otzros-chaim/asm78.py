# חלקים ז–ח: תיקוני עריכה אחרי הקריאה (על inyan ו-q), איחוד החלקים ומספרי השורות של המקורות
import re,os
RD=lambda f:open(f,encoding='utf8').read()
def WR(f,t): open(f,'w',encoding='utf8').write(t)
# (ישן, חדש, סיבה)
E={
'yaakov-1':[('נשאר מקומה רֵק ופנוי','נשאר מקומה ריק ופנוי','כתיב')],
'yaakov-2':[('שתי זרועות דזעיר אנפין ע"צ עצמו','שתי זרועות דזעיר אנפין עצמו','ע"ח: דז"א עצמו'),
  ('אשר היא מלובשת בכל יסוד זעיר אנפין','אשר היא מלובשת בכלי יסוד זעיר אנפין','ע"ח: תוך כלי'),
  ('היא בחינה שהיא שורש העיקרית','היא בחינת המלכות שהיא שורש העיקרית','ע"ח: בחינת המלכות')],
'rachel-1':[],
'rachel-2':[('אמצעיים דנצח והוד שלה,','אמצעיים דנצח והוד שלו,','ע"ח: שלו'),('ואז יכול לעלותה על לוחות הברית','ואז יכול לעלות עד לוחות הברית','ע"ח: לעלות עד מקום הברית'),
  ('אבל אתה שהוא מבחינת לאה','אבל עתה שהוא מבחינת לאה','ע"ח: אבל עתה')],
'rachel-3':[('ואין שם נעשה פרצופי','ואין שם נעשים פרצופי','לשון'),('גורם שגם למעלה יוציא במקום','גורם שגם למעלה במקום','ע"ח')],
'hearot-1':[('והנה נידע שהיסוד','והנה נודע שהיסוד','ע"ח'),('והוא צד הפנימי כנודע','והוא צד הפנים כנודע','ע"ח'),
  ('עוד יש פירוש שני,\nוהוא שגם אחר','עוד יש פירוש שלישי,\nוהוא שגם אחר','ע"ח: ג\''),('כולם הם דרך פנים דזעיר אנפין דיעקב','כולם הם דרך פנים דזעיר אנפין','ע"ח: בצד הפנים של ז"א')],
'hearot-2':[('לעניות דעתי שמואל מה שאמרו','לעניות דעתי שמבואר מה שאמרו','לפי הענין בלבד'),('הארות גדולות,\nמצד כי','הארות גדולות מאד,\nכי','ע"ח: מאד'),
  ('וכיון שמוציאין פתח פתוח','וכיון שמוצאין פתח פתוח','ע"ח: שמוצא'),('ועתה בחזרת פנים בפנים לוקחת','ועתה בחזרתה פנים בפנים לוקחת','ע"ח: בחזרתה')],
'hearot-3':[('פרשת וילך רפ"ו עמוד א','פרשת וילך דף רפ"ו עמוד א','השמטה')],
'onaah-1':[('ואמנם מיתיקם הוא','ואמנם מיתוקם הוא','לשון'),('כי מחיצת כלי יסוד','כי מחיצות כלי יסוד','לשון')],
'onaah-2':[]}
P={'yaakov':2,'rachel':3,'hearot':3,'onaah':2}
def one(d,n):
    inn=RD(f'{d}/inyan-{n}.txt').rstrip('\n'); q=RD(f'{d}/q-{n}.txt').rstrip('\n')
    R=[l.split('\t',1) for l in RD(f'{d}/refs-new-{n}.txt').split('\n') if '\t' in l]
    q='\n'.join(l+(f'\x05{i}\x05' if '⟪' in l else '') for i,l in enumerate(q.split('\n'),1))
    for a,b,_ in E[f'{d}-{n}']:
        assert inn.count(a)==1 and q.count(a)==1,(d,n,a,inn.count(a),q.count(a)); inn=inn.replace(a,b); q=q.replace(a,b)
    return inn,q,R
out=''
for d,N in P.items():
    ps=[one(d,n) for n in range(1,N+1)]
    inn='\n\n\n'.join(p[0] for p in ps)+'\n'
    q='\n\n\n'.join(re.sub(r'\x05(\d+)\x05',lambda m:f'\x05{k}:{m[1]}\x05',p[1]) for k,p in enumerate(ps))+'\n'
    mp={m:i for i,l in enumerate(q.split('\n'),1) for m in re.findall(r'\x05([\d:]+)\x05',l)}
    q=re.sub(r'\x05[\d:]+\x05','',q); assert q.replace('⟪','').replace('⟫','')==inn,d
    WR(d+'/inyan.txt',inn); WR(d+'/q.txt',q)
    o=[]
    for k,p in enumerate(ps):
        for key,s in p[2]:
            a,_,j=key.partition('.'); o.append(f"{mp[f'{k}:{a}']}{'.'+j if j else ''}\t{s}")
    out+=f'={d}/q.txt\n'+'\n'.join(o)+'\n'
    cat=lambda f,sep:sep.join(RD(f'{d}/{f}-{n}.txt').strip('\n') for n in range(1,N+1))+'\n'
    for f,sep in(('text','\n\n'),('eifa-print','\n\n'),('marks','\n')): WR(f'{d}/{f}.txt',cat(f,sep))
    e=cat('eifa-open','\n\n').replace('נכתב בצדו, הגה','נכתב בצדו הגה')
    if d=='yaakov':
        for a,b in(('ומעלים אותם לא"א לתקנם','ומעלים אותם לאבא ואמא לתקנם'),('שאם שש קצוות בערך','שהם שש קצוות בערך')): assert e.count(a)==1,a; e=e.replace(a,b)
    WR(f'eifa/{d}.txt',e)
    for l in RD(d+'/marks.txt').split('\n'):
        if '\t' in l:
            ph=l.split('\t')[1].replace('|',''); assert inn.count(ph)==1,(d,l,inn.count(ph))
t=RD('refs.txt').split('=yaakov/q.txt')[0].rstrip('\n')+'\n'; WR('refs.txt',t+out)
WR('fix78-edit.tsv','\n'.join(f'{k}\t{a}\t{b}\t{r}'.replace('\n',' / ') for k,v in E.items() for a,b,r in v)+'\n')
