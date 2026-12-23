import sys,fitz,glob,os,collections
sys.path.insert(0,'/home/claude/er')
import patch as P, addhag as A, rn2, renum as R, hl, hchk
from specs import SPECS as ER_SPECS
def N(key,word,dh,text,nth=0): return dict(key=key,word=word,dh=dh,text=text,nth=nth)
NOTES={
 'עירובין':[N('שעשאה מן הצד','הצד','מן הצד','שמתח הזמורה מזה לזה באמצעיתו ולא על ראשיהן:'),
   N('לא נכנסו לנמל','לנמל','לנמל','פורט"ו בלע"ז ששם הספינות יוצאות מן הים לשפתו:'),
   N('ההוא תונבא','תונבא','תונבא','אשדורדישי"ן ואוכלת ואינה יודעת מה:'),
   N('פותח ונועל בו','ונועל','למחר פותח ונועל','ועל האיסקופה הוא עומד ומטלטל מפתח מאיסקופה למנעול על דרך אויר האיסקופה דאין טלטול אלא בכרמלית:')],
 'פסחים':[N('יבדוק בתוך המועד','המועד','בתוך המועד','בשעה ששית שהוא מועד הביעור:'),N('=המועד','המועד','לאחר המועד','משש שעות ולמעלה עד שתחשך:'),
   N('ושכר המדי, וחומץ האדומי','המדי','שכר המדי','לפי שבאותן הימים אין נוהגין לעשות שכר אלא מתמרים ובמדי עושין שכר ממי שעורין כעין אותן שלנו קרי ליה שכר המדי:'),
   N('אבל בחסיסי','בחסיסי','בחסיסי','קמחא דאבשונא:'),
   N('פסחים עד חצות','חצות','עד חצות','חצי היום:'),
   N('מקום שנהגו שלא לעשות','לעשות','שלא לעשות','כדי שלא יהא טרוד במלאכה וישכח ביעור חמצו ושחיטת הפסח ותקון מצה לצורך הלילה דמצוה לטרוח מבעוד יום כדי להסב מהר כדאמר בפרק בתרא (דף קט:) חוטפין מצה בלילי פסחים בשביל תינוקות שלא ישנו:')],
 'סוכה':[N('טלטול בעלמא','בעלמא','טלטול בעלמא','אין בו צד איסור אלא כמטלטל עצים וכיון דמן התורה הוא במקדש כל שבעה למה אסרוהו מה סייג לתורה מצאו בו:'),N('בקי ללמוד','ללמוד','ללמוד','נענועו או ברכתו:')],
 'ביצה':[N('כל המחוסר צידה','צידה','המחוסר צידה','שצריך לצודו:')],
 'מגילה':[],
 'מועד קטן':[N('בין קיבולת בין שאינה','קיבולת','קיבולת','לעשות בכך וכך (שרי):')],
}
def find13(doc,key):
    for p in doc:
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if abs(s['size']-13.2)<0.2 and key in s['text']: return p.number
ER_TAGDOC=fitz.open("/home/claude/er/z/עירובין/מהדורה רגילה/רי״ף עירובין – שלם.pdf"); ER_TAG=(ER_TAGDOC,13,fitz.Rect(476.9,709.6,515.6,719.6),717.1)
PE_TAGDOC=fitz.open("/home/claude/er/z/פסחים/מהדורה רגילה/רי״ף פסחים – שלם.pdf"); PE_TAG=(PE_TAGDOC,31,fitz.Rect(484.2,566.6,517.8,578.0),574.8)
PE_SPEC=dict(pagekey='כגון כותח הבבלי',linekey='כגון כותח הבבלי',Ytop=366,Yc=561,U=7.5,D=5.5,base0=565.65,
  body='"תערובת חמץ עוברים עליו משום בל יראה ובל ימצא כגון המורייס וכותח הבבלי"',ref='(שו"ע או"ח סי\' תמ"ב סעי\' א\').')
MG_TAGDOC=fitz.open('/home/claude/er/z/מגילה/מהדורה רגילה/רי״ף מגילה – שלם.pdf'); MG_TAG=(MG_TAGDOC,55,fitz.Rect(479.9,449.0,518.9,459.4),456.7)
MG_SPEC=dict(pagekey='רשאין לעקור רגליהם',linekey='שיגמור ש',Ytop=345,Yc=551.0,U=26.0,D=0,base0=534.5,
  body='"ויש מי שאומר שצריכין להמתין עד שיסיימו הצבור לענות אמן אחר ברכת שים שלום (וכן המנהג)"',ref='(שו"ע ורמ"א או"ח סימן קכ"ח סעיף ט"ז).')
BE_FIX=[('ואשתו פסקון רב','ואשתו פסק רב'),('לילך ולוא אסרינן','לילך ולא אסרינן')]
def build(m,ed,f,out,verbose=False):
    tmp='/tmp/_b1.pdf'; P.patch(f,tmp)
    if m=='ביצה': P.patch(tmp,'/tmp/_b2.pdf',FIX=BE_FIX,force=True); tmp='/tmp/_b2.pdf'
    doc=fitz.open(tmp)
    pm0=hchk.pagemap(doc)
    notes=rn2.locate(doc,[dict(n) for n in NOTES[m]])
    log=[]
    if notes:
        info,pp,shift=rn2.plan(doc,notes)
        nch,sq=rn2.renumber(doc,info,pp,shift); log.append(('renumbered',nch,'squeezed',sq))
    A.find_page=find13
    specs=[(dict(sp),ER_TAG) for sp in ER_SPECS] if m=='עירובין' else [(dict(PE_SPEC),PE_TAG)] if m=='פסחים' else [(dict(MG_SPEC),MG_TAG)] if m=='מגילה' else []
    stars=[]
    for sp,tag in specs:
        pos=A.star_pos(doc,sp,find13)
        if pos: pos['spec']=sp; pos['tag']=tag; stars.append(pos)
    if stars:
        hinfo,pm,hshift=hl.plan(doc,stars,pm0)
        log.append(('relettered',)+hl.reletter(doc,hinfo,pm,hshift))
        for st in stars:
            st['spec']['mark']=st['letter']; log.append(('hag',st['letter'],A.apply(doc,st['spec'],st['tag'],find13)))
    if notes:
        # addhag may have shifted nothing in the Rif; relocate notes (page objects changed) keeping numbers
        loc2={ (n['key'],n.get('nth',0)):n for n in rn2.locate(doc,[dict(n) for n in NOTES[m]])}
        for n in notes:
            l=loc2[(n['key'],n.get('nth',0))]; n.update(pno=l['pno'],base=l['base'],wx=l['wx'],col=l['col'])
        by=collections.defaultdict(list)
        for n in notes: by[n['pno']].append(n)
        for pno in sorted(by): log.append(rn2.add_notes(doc,by[pno]))
    doc.save(out,garbage=4,deflate=True)
    # verify
    d2=fitz.open(out); info=R.scan(d2); pp,probs=R.perakim(info)
    bad=[]
    for i,pg in enumerate(info):
        ms={x['n'] for x in pg['markers']}; ls=[x['n'] for x in pg['labels']]; prev={x['n'] for x in info[i-1]['markers']} if i else set()
        ex=[x for x in ls if x not in ms and x not in prev]; mi=[x for x in ms if x not in set(ls)]
        if ex or mi: bad.append((pg['pno']+1,ex,mi))
    hi,hpm,hprobs,hbad,hstars=hchk.check(d2)
    order=[pg['pno']+1 for pg in hi if [l['t'] for l in pg['labels'] if l['t'] in [m['t'] for m in pg['markers']]]!=[m['t'] for m in pg['markers']]]
    if hprobs or hbad or hstars or order: bad=bad+[('H',hprobs,hbad,hstars,order)]
    return log,probs,bad
if __name__=='__main__':
    only=sys.argv[1:]
    for m in NOTES:
        if only and m not in only: continue
        for ed in ['מהדורה רגילה','מהדורת כבוד']:
            os.makedirs(f'outN/{m}/{ed}',exist_ok=True)
            for f in sorted(glob.glob(f'z/{m}/{ed}/*.pdf')):
                log,probs,bad=build(m,ed,f,f'outN/{m}/{ed}/'+os.path.basename(f))
                print(m,ed[-5:],os.path.basename(f)[-11:],'PROBS',probs,'BAD',bad)
                if ed=='מהדורה רגילה' and 'שלם' in f:
                    for l in log: print('    ',l)
