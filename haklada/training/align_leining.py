# Usage: python3 align_leining.py <work dir> ; matches the reading of the parsha with the exact text of the Chumash
import json,os,re,sys,urllib.request
from rapidfuzz import fuzz
os.chdir(sys.argv[1]); os.makedirs('ref',exist_ok=True); os.makedirs('fixed',exist_ok=True)
REF={177237:'Exodus.21.1-24.18',176328:'Exodus.18.1-20.23',174425:'Exodus.10.1-13.16',172818:'Exodus.1.1-6.1',169755:'Genesis.37.1-40.23'}
def fl(t): return [y for x in t for y in fl(x)] if isinstance(t,list) else [t]
def ref(r):
    p='ref/%s.txt'%r
    if not os.path.exists(p):
        d=json.load(urllib.request.urlopen('https://www.sefaria.org/api/v3/texts/%s?version=hebrew'%r))
        t=' '.join(fl(d['versions'][0]['text'])); t=re.sub('<[^>]+>|&[a-z]+;|\\{[פס]\\}',' ',t).replace('\u05be',' ')
        open(p,'w').write(' '.join(re.sub('[^א-ת ]','',t).split()))
    return open(p).read().split()
def holy(w):
    w=re.sub('^([ולבכמש]*)יהוה$',"\\1ה'",w); w=re.sub('^([והלבכמש]*)אלה(ים|י|יך|יכם|ינו|יהם|יו)$','\\1אלק\\2',w); return w
tr=str.maketrans({**dict.fromkeys('תסשצז','S'),**dict.fromkeys('טד','D'),**dict.fromkeys('קכךגח','K'),**dict.fromkeys('בפף','B'),'ל':'L','מ':'M','ם':'M','נ':'N','ן':'N','ר':'R'})
sk=lambda s:re.sub('[^A-Z]','',s.translate(tr))
tot=0
for i,r in REF.items():
    if not os.path.exists('tr/%d.json'%i): print('no transcript yet',i); continue
    W=ref(r); chars='';own=[]
    for k,w in enumerate(W):
        s=sk(holy(w).replace("ה'",'אדני') if 'יהוה' in w else w); chars+=s; own+=[k]*len(s)
    seg=json.load(open('tr/%d.json'%i)); out=[];a=0;pos=0
    while a<len(seg):
        best=None
        for b in range(a+1,len(seg)+1):
            if seg[b-1]['e']-seg[a]['s']>26: break
            if seg[b-1]['e']-seg[a]['s']<5: continue
            q=sk(' '.join(x['t'] for x in seg[a:b]))
            if len(q)<12: continue
            lo=max(0,pos-250); al=fuzz.partial_ratio_alignment(q,chars[lo:pos+500])
            if not al: continue
            x,y=lo+al.dest_start,lo+al.dest_end; sc=fuzz.ratio(q,chars[x:y])
            v=sc+min(b-a,6)*.8
            if sc>=72 and (not best or v>best[0]): best=(v,sc,b,x,y)
        if best:
            v,sc,b,x,y=best; k1,k2=own[x],own[min(y,len(own))-1]
            if x>0 and own[x-1]==k1 and own.index(k1)<x-1: k1+=1          # starts in the middle of a word
            out.append({'s':seg[a]['s'],'e':seg[b-1]['e'],'t':' '.join(map(holy,W[k1:k2+1])),'heard':' '.join(z['t'] for z in seg[a:b]),'score':round(sc)}); pos=y; a=b
        else: a+=1
    d=sum(o['e']-o['s'] for o in out)/60; tot+=d
    json.dump(out,open('fixed/%d.json'%i,'w'),ensure_ascii=False,indent=0); print(i,len(out),'pieces %.1f min'%d)
    for o in out[5:len(out):max(1,len(out)//4)]: print('  ',o['score'],'|',o['heard'][:110],'\n      ->',o['t'][:110])
print('total %.1f min'%tot)
