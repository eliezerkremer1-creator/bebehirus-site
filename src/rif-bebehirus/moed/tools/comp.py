import re,json,collections
G={c:v for c,v in zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400])}
G.update({'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90})
def gem(s): return sum(G.get(c,0) for c in s)
def clean(t):
    t=re.sub(r'<small>(.*?)</small>',r'\1',t); t=re.sub(r'<[^>]+>','',t); return ' '.join(t.split())
# SA OC
sa={}
cur=None
for line in open('src/sa_oc.txt'):
    m=re.match(r'<h2>סימן ([א-ת]+)</h2>',line)
    if m: cur=gem(m.group(1)); continue
    line=re.sub(r'^<b>.*?</b><br>','',line)
    m=re.match(r'\(([א-ת]+)\) ?(.*)',line.strip())
    if m and cur: sa[(cur,gem(m.group(1)))]=clean(m.group(2))
json.dump({f'{a},{b}':v for (a,b),v in sa.items()},open('sa_oc.json','w'),ensure_ascii=False)
# book refs
t=open('rif.txt').read()
pg=None;refs=[];prev=[]
for l in t.split('\n'):
    m=re.match(r'@@(\d+)',l)
    if m: pg=int(m.group(1)); continue
    if l.startswith('[שו"ע') or l.startswith('[רמב"ם'):
        s=l.split('·')[0]
        if 'שו"ע' in s:
            body=s.replace('[שו"ע','').replace(']','').replace("'",'')
            for part in body.split(','):
                w=part.split()
                # optional chelek marker
                ch='או"ח'
                if w and w[0] in('יו"ד','חו"מ','אה"ע','או"ח'): ch=w[0]; w=w[1:]
                if len(w)>=2:
                    refs.append((pg,ch,gem(w[0]),gem(w[1]),' '.join(x for x in prev[-4:])))
                elif len(w)==1: refs.append((pg,ch,gem(w[0]),0,' '.join(prev[-4:])))
    elif l.strip() and not re.fullmatch(r'[\d.,:;]+',l.strip()): prev.append(l.strip())
print(len(refs), collections.Counter(r[1] for r in refs))
h=' '.join(open('hag.txt').read().split())
hrefs=set()
for m in re.finditer(r"(או\"ח|יו\"ד|חו\"מ|אה\"ע)? ?סי(?:'|מן) ([א-ת\"]+) סעי(?:'|ף) ([א-ת\"]+)(?:'? וסעי' ([א-ת\"]+))?",h):
    hrefs.add((gem(m.group(2)),gem(m.group(3))))
    if m.group(4): hrefs.add((gem(m.group(2)),gem(m.group(4))))
print(len(hrefs))
json.dump({'refs':refs,'hrefs':sorted(hrefs)},open('refs.json','w'),ensure_ascii=False)
flag=re.compile(r'הגה|ויש אומרים|וי"א|ויש מי ש|ויש חולק|ויש מתיר|ויש אוסר|ויש מחמיר|ויש מקיל|ויש מפרש|\(ויש')
seen=set();out=[]
missing_seif=0
for pg,ch,si,se,ctx in refs:
    if ch!='או"ח': continue
    if (si,se) in seen: continue
    seen.add((si,se))
    txt=sa.get((si,se))
    if txt is None: missing_seif+=1; print('NOSEIF',pg,si,se,ctx[-60:]); continue
    if flag.search(txt) and (si,se) not in hrefs: out.append((pg,si,se,ctx,txt))
print('unique OC refs',len(seen),'flagged-uncovered',len(out),'noseif',missing_seif)
json.dump(out,open('flag1.json','w'),ensure_ascii=False)
sims=collections.Counter(s for (_,c,s,_,_) in refs if c=='או"ח')
print(sorted(sims.items()))
