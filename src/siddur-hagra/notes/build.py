import json,re,unicodedata,sys
def cl(s): return re.sub(r'\s+',' ',re.sub(r'[^\u05d0-\u05ea ]','',unicodedata.normalize('NFD',s.replace('\u05be',' ')))).strip()
MR={int(k):v.strip() for k,v in json.load(open('notes/mr.json')).items()}
SUB={o['id']:o for o in json.load(open('notes/sub.json'))}
RAW={d['id']:d for d in json.load(open('notes/raw.json'))}
def heb(n):
    out=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק')]:
        while n>=v: out+=c; n-=v
    if n in (15,16): return out+{15:'טו',16:'טז'}[n]
    for v,c in zip([90,80,70,60,50,40,30,20,10,9,8,7,6,5,4,3,2,1],'צפעסנמלכיטחזוהדגבא'):
        if n>=v: out+=c; n-=v
    return out
AB={'נט"י':'נטילת ידים','ענט"י':'"על נטילת ידים"','א"א':'אין אומרים','וא"א':'ואין אומרים','יוה"כ':'יום הכפורים','ט"ב':'תשעה באב','אפי\'':'אפילו','א"צ':'אין צריך','וא"צ':'ואין צריך','ק"ש':'קריאת שמע','ס"ת':'ספר תורה','בהכ"נ':'בית הכנסת','בהמ"ז':'ברכת המזון','ברהמ"ז':'ברכת המזון','יו"ט':'יום טוב','ר"ח':'ראש חודש','ר"ה':'ראש השנה','חוה"מ':'חול המועד','ג"כ':'גם כן','אח"כ':'אחר כך','כ"ש':'כל שכן','ע"פ':'על פי','עה"ש':'עלות השחר','ט"ק':'טלית קטן','ש"י':'של יד','ש"ר':'של ראש','פי\'':'פירוש','כ"א':'כי אם','בפה"א':'"בורא פרי האדמה"','בפה"ע':'"בורא פרי העץ"','צ"ל':'צריך להיות','ז"ל':'ז"ל','ח"ו':'חס ושלום','בבהכ"ס':'בבית הכסא','עיה"כ':'ערב יום הכפורים','בעיה"כ':'בערב יום הכפורים','ש"ת':'שמחת תורה','שמ"ע':'שמיני עצרת','מ"ש':'מוצאי שבת','נ"ח':'נר חנוכה','חה"מ':'חול המועד','ע"ש':'ערב שבת'}
def ex(s):
    for a,b in AB.items(): s=re.sub(r'(?<![א-ת"\'])([ובלכמהש]?)'+re.escape(a)+r'(?![א-ת"])',lambda m:m[1]+b,s)
    return s
ABM={k:v for k,v in AB.items() if k in ('נט"י','ענט"י','ק"ש','ס"ת','בהכ"נ','בהמ"ז','ברהמ"ז','יו"ט','ר"ח','ר"ה','חוה"מ','חה"מ','ג"כ','אח"כ','כ"ש','בפה"א','בפה"ע','א"צ','וא"צ','צ"ל',"אפי'","פי'",'יוה"כ','עיה"כ','בעיה"כ')}
def exm(s):
    for a,b in ABM.items(): s=re.sub(r'(?<![א-ת"\'])([ובלכמהש]?)'+re.escape(a)+r'(?![א-ת"])',lambda m:m[1]+b,s)
    return s.replace('ישמאלים','ישמעאלים')
def mrtext(n):
    t=MR[n]; t=re.sub(r'\s*\((?:עי\'|עיין|ע\'|עיי"ש|פעולת שכיר|ר"ל)[^)]*\)','',t); t=re.sub(r'[.:\s]+$','',t)
    return exm(t)
def cleanae(s):
    s=re.sub(r',?\s*(ועי\'|ועיין|ועמ"ש|עמ"ש|ותמצאנו|וע"ע)[^)]*(?=\))','',s)
    s=re.sub(r'\(([^()]*)\)',lambda m:'('+m[1].replace('תומע"ר','תוספת מעשה רב').replace('מע"ר','מעשה רב סי׳').replace('בהגר"א','ביאור הגר"א').replace("סי'",'סי׳')+')',s)
    s=re.sub(r"מעשה רב סי׳ ([א-ת]+)\"?([א-ת]?)'?",lambda m:'מעשה רב סי׳ '+m[1]+m[2],s)
    return ex(s)
DEC={}; order=[]
for f in ('notes/dec1.txt','notes/dec2.txt'):
    for l in open(f):
        l=l.rstrip('\n')
        if '|' in l: k,v=l.split('|',1); DEC[k]=v; order.append(k)
final=[]  # (block, subid, text, kind)
seen=set()
ids=list(SUB)+[k for k in order if k not in SUB]
def key(k):
    b,_,r=k.partition('.'); m=re.match(r'(\d+)(.*)',r); return (int(b),int(m[1]),m[2])
for k in sorted(set(ids),key=key):
    o=SUB.get(k); b=int(k.split('.')[0]); txt=None; kind=''
    if k in DEC:
        v=DEC[k]
        if v=='-': continue
        if v.startswith('='): n=int(v[1:]); txt=mrtext(n)+f' (מעשה רב סי׳ {heb(n)}).'; kind='MR'
        else:
            txt=v; kind='own'
            if 'סי׳ ?' in txt:
                base=SUB.get(k.rstrip('b'))
                body=set(cl(ex(re.sub(r'\([^)]*\)','',base['txt'] if base else txt))).split()); best=(0,0)
                for g,t in MR.items():
                    w=set(cl(ex(t)).split()); ov=len(body&w)/max(1,len(body))
                    if ov>best[1]: best=(g,ov)
                txt=txt.replace('מעשה רב סי׳ ?','מעשה רב סי׳ '+heb(best[0]) if best[1]>=.45 else 'מעשה רב'); kind+=f' mr?{best}'
    elif o and o['ov']>=.8:
        n=o['mr']
        if o['mrlen']<=1.5*o['blen']: txt=mrtext(n)+f' (מעשה רב סי׳ {heb(n)}).'; kind='MRauto'
        else:
            txt=cleanae(o['txt']); txt=re.sub(r'מעשה רב סי׳ [א-ת]+',f'מעשה רב סי׳ {heb(n)}',txt,count=1); kind='MRabr'
    if not txt: continue
    c=cl(txt)
    if c in seen: continue
    seen.add(c); final.append(dict(block=b,id=k,txt=txt,kind=kind))
json.dump(final,open('notes/final.json','w'),ensure_ascii=False,indent=0)
print(len(final),sum(len(f['txt']) for f in final))
import collections; print(collections.Counter(f['kind'].split()[0] for f in final))
for f in final:
    if f['kind'].startswith(('MRauto','MRabr')) or 'mr?' in f['kind']: print(f['id'],f['kind'],'|',f['txt'][:260])
