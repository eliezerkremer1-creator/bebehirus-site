# חלק ו: תיקוני עריכה אחרי הקריאה, איחוד שני חלקי שער המלכים, מקורות
import re,os
RD=lambda f:open(f,encoding='utf8').read()
def WR(f,t): open(f,'w',encoding='utf8').write(t)
E={ # קובץ בסיס -> [(ישן,חדש)] ; חל על inyan, q
'melachim|-1':[('עולם מתחיל מחסד ולמעלה','עולם מתחיל מחסד ולמטה')],
'melachim|-2':[('והטעם הוא במה שיתבאר, הקדמה אחת','והטעם הוא במה שנאמר הקדמה אחת'),
  ('כנזכר לעיל.\n\nוגם מתי נשברו אחוריים דאבא ואמא.','כנזכר לעיל,\nוגם מתי נשברו אחוריים דאבא ואמא.')],
'partzufim|':[('משמאל אל מימין','משמאל א"ל מימין'),('להתפשט בתחתינים','להתפשט בתחתונים'),('ואלו שני קוים ימין','ואילו שני קוים ימין')],
'nukva|':[('בכותל אחד לשנים לבד','בכותל אחד לשניהם לבד'),
  ('ואם כן החמש גבורות גם כן אחר שכבר יצאו גם הם מיסוד בינה ונתגלו,\nלמעלה בשלמא בזעיר','ואם כן החמש גבורות גם כן, אחר שכבר יצאו גם הם מיסוד בינה ונתגלו למעלה,\nבשלמא בזעיר')]}
refs=[]
def refload(f): return [l.split('\t',1) for l in RD(f).split('\n') if '\t' in l]
def fix(d,s):
    inn=RD(f'{d}/inyan{s}.txt').rstrip('\n'); q=RD(f'{d}/q{s}.txt').rstrip('\n'); R=refload(f'{d}/refs-new{s}.txt')
    L=q.split('\n'); TL=[(l+(f'\x05{i}\x05' if '⟪' in l else '')) for i,l in enumerate(L,1)]
    q='\n'.join(TL)
    for a,b in E[f'{d}|{s}']:
        for nm in 'iq':
            t=inn if nm=='i' else q
            if b in t: continue
            t2=t.replace('⟪','').replace('⟫','')
            if a not in t:
                assert a in t2,(d,s,nm,a)
                raise SystemExit(('quote inside',a))
            t=t.replace(a,b)
            if nm=='i': inn=t
            else: q=t
    if s=='-2': # אין שוברים ענין באמצע משפט
        for nm in 'iq':
            t=inn if nm=='i' else q
            bl=t.split('\n\n'); o=[bl[0]]
            for b in bl[1:]:
                p=o[-1]; e=re.sub(r'\x05\d+\x05$','',p).rstrip().rstrip('⟫')
                if e.endswith(',') and p.strip() and not b.startswith('\n') and p.count('\n')+b.count('\n')+2<=9: o[-1]=p+'\n'+b
                else: o.append(b)
            t='\n\n'.join(o)
            if nm=='i': inn=t
            else: q=t
    return inn,q,R
def fin(d,parts):
    inn='\n\n\n'.join(p[0] for p in parts)+'\n'
    qs=[]; 
    for k,p in enumerate(parts): qs.append(re.sub(r'\x05(\d+)\x05',lambda m:f'\x05{k}:{m[1]}\x05',p[1]))
    q='\n\n\n'.join(qs)+'\n'; mp={}
    for n,l in enumerate(q.split('\n'),1):
        for m in re.findall(r'\x05([\d:]+)\x05',l): mp[m]=n
    q=re.sub(r'\x05[\d:]+\x05','',q)
    assert q.replace('⟪','').replace('⟫','')==inn,d
    WR(d+'/inyan.txt.new',inn); WR(d+'/q.txt.new',q)
    out=[]
    for k,p in enumerate(parts):
        for key,src in p[2]:
            a,_,j=key.partition('.'); out.append(f"{mp[f'{k}:{a}']}{'.'+j if j else ''}\t{src}")
    return f'={d}/q.txt\n'+'\n'.join(out)+'\n'
r=fin('melachim',[fix('melachim','-1'),fix('melachim','-2')])
for d in('partzufim','nukva'):
    if not os.path.exists(d+'/orig'): os.mkdir(d+'/orig'); [WR(f'{d}/orig/{x}',RD(f'{d}/{x}')) for x in('inyan.txt','q.txt','refs-new.txt')]
    r+=fin(d,[fix(d,'')])
for d in('melachim','partzufim','nukva'):
    for x in('inyan','q'): os.replace(f'{d}/{x}.txt.new',f'{d}/{x}.txt')
t=RD('refs.txt'); t=t.split('=melachim/q.txt')[0].rstrip('\n')+'\n'; WR('refs.txt',t+r)
cat=lambda ns,sep:sep.join(RD(n).strip('\n') for n in ns)+'\n'
WR('melachim/marks.txt',cat(['melachim/marks-1.txt','melachim/marks-2.txt'],'\n'))
WR('eifa/melachim.txt',cat(['melachim/eifa-open-1.txt','melachim/eifa-open-2.txt'],'\n\n'))
WR('melachim/text.txt',cat(['melachim/text-1.txt','melachim/text-2.txt'],'\n\n')); WR('melachim/eifa-print.txt',cat(['melachim/eifa-print-1.txt','melachim/eifa-print-2.txt'],'\n\n'))
for f,a,b in[('eifa/melachim.txt','כי תשע התאין דמלכות','כי תשע תתאין דמלכות'),('eifa/melachim.txt','בעץ חיים נכתב בצדו, הגהות','בעץ חיים נכתב בצדו הגהות')]:
    t=RD(f); assert a in t or b in t; WR(f,t.replace(a,b))
