# same text in later places (Mincha, Maariv, Shabbos, Yom Tov) gets the nikud of Shacharis,
# which was checked word by word against Azor Eliyahu. Only where the letters are identical.
import json,re
key=lambda s: re.sub(r'[^\u05D0-\u05EA]','',s)
def segs(x): return [g for g in re.split(r'(?<=[:.])\s+',x) if g.strip()]
src={}
for i in range(1,5):
    for t,x in json.load(open(f'sec{i}.json')):
        if t in('t','big') and isinstance(x,str):
            for g in segs(x):
                if len(g.split())>=4: src.setdefault(key(g),g)
log=[];n=0
for i in range(5,12):
    D=json.load(open(f'sec{i}.json'))
    for e in D:
        if e[0] not in('t','big') or not isinstance(e[1],str): continue
        out=[]
        for g in segs(e[1]):
            s=src.get(key(g))
            if s and s!=g and len(g.split())>=4:
                # keep the ending punctuation of this place
                end=g[-1] if g[-1] in ':.' else ''
                s2=s[:-1]+end if s[-1] in ':.' and end else s
                log.append(f'sec{i}: {g}\n   -> {s2}'); out.append(s2); n+=1
            else: out.append(g)
        e[1]=' '.join(out)
    json.dump(D,open(f'sec{i}.json','w'),ensure_ascii=False)
open('harmonize.log','w').write('\n'.join(log)); print(n)
