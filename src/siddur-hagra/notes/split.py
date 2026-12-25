import json,re,unicodedata
def cl(s): return re.sub(r'\s+',' ',re.sub(r'[^\u05d0-\u05ea ]','',unicodedata.normalize('NFD',s.replace('\u05be',' ')))).strip()
MR={int(k):v.strip() for k,v in json.load(open('notes/mr.json')).items()}
AB={'נט"י':'נטילת ידים','ענט"י':'על נטילת ידים','א"א':'אין אומרים','יוה"כ':'יום הכפורים','ט"ב':'תשעה באב','אפי\'':'אפילו','וכו\'':'וכו','א"צ':'אין צריך','ב"ש':'ברוך שאמר','ק"ש':'קריאת שמע','ברכה"ת':'ברכת התורה','ס"ת':'ספר תורה','ש"ץ':'שליח צבור','בהכ"נ':'בית הכנסת','בהמ"ז':'ברכת המזון','ברהמ"ז':'ברכת המזון','יו"ט':'יום טוב','ר"ח':'ראש חודש','ר"ה':'ראש השנה','חוה"מ':'חול המועד','ג"כ':'גם כן','אח"כ':'אחר כך','כ"ש':'כל שכן','ע"פ':'על פי','עה"ש':'עלות השחר','ט"ק':'טלית קטן','ד"א':'ארבע אמות','ש"י':'של יד','ש"ר':'של ראש','פי\'':'פירוש','ב"ה':'ברוך הוא'}
def ex(s):
    for a,b in AB.items(): s=re.sub(r'(?<![א-ת"])([ובלכמהש]?)'+re.escape(a)+r'(?![א-ת"])',lambda m:m[1]+b,s)
    return s
MW={g:set(cl(ex(t)).split()) for g,t in MR.items()}
N=json.load(open('notes/raw.json'))
out=[]
for d in N:
    t=d['txt']
    t=re.sub(r'\s*\[AE [^\]]*\]','',t); t=re.sub(r'\s*\(footnotes?:.*$','',t); t=re.sub(r'\s*\(AE footnote.*$','',t)
    t=re.sub(r'^\((heading|small-print|top|continuation|AE)[^)]*\)\s*','',t); t=re.sub(r'\s*UNCLEAR.*$','',t)
    for k,s in enumerate([x.strip() for x in t.split(' / ') if x.strip()]):
        body=cl(ex(re.sub(r'\([^)]*\)','',s))).split()
        best=(0,0)
        if len(body)>=3:
            for g,w in MW.items():
                ov=sum(x in w for x in body)/len(body)
                if ov>best[1]: best=(g,ov)
        cite=re.findall(r'\(([^()]*)\)\.?$',s)
        out.append(dict(id=f"{d['id']}.{k+1}",txt=s,mr=best[0],ov=round(best[1],2),mrlen=len(MR.get(best[0],'')),blen=len(s)))
json.dump(out,open('notes/sub.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(out),sum(o['blen'] for o in out))
hi=[o for o in out if o['ov']>=.8]; print('mr>=.8',len(hi),sum(o['blen'] for o in hi)); mid=[o for o in out if .6<=o['ov']<.8]; print('mid',len(mid))
print('rest chars',sum(o['blen'] for o in out if o['ov']<.8))
