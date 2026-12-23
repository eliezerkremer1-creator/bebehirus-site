import re,sys,json,subprocess,collections,glob
name,pdf,NP=sys.argv[1],sys.argv[2],int(sys.argv[3]); masname=sys.argv[4]
S=f'src_{name}/'; PFX=name+'_'
subprocess.run(['python3','ext2.py',pdf,PFX,str(NP)],check=True)
G={c:v for c,v in zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400])}
G.update({'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90})
gem=lambda s:sum(G.get(c,0) for c in s)
def N(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[\u0591-\u05c7]','',t); return re.sub(r'[^\u05d0-\u05ea]','',t)
def N2(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\([^)]{0,160}\)',' ',t); t=re.sub(r'\[[^\]]{0,40}\]',' ',t); t=re.sub(r'[\u0591-\u05c7]','',t); return re.sub(r'[^\u05d0-\u05ea]','',t)
hdrline=re.compile(r'^.*רי״ף .* '+masname+'.*$',re.M)
rep=open(name+'_report.txt','w')
P=lambda *a: print(*a,file=rep)
# ---------- 1. Rashi
rs=''.join(open(f).read() for f in glob.glob(S+'rash*.txt'))
src=N(rs)+'#'+N2(rs)
t=hdrline.sub('',open(PFX+'rashi.txt').read())
pages=re.split(r'@@(\d+)',t); bad=[];tot=0
for pi in range(1,len(pages),2):
    notes=re.split(r'\n(\d+)\n',pages[pi+1])
    for i in range(1,len(notes),2):
        body=re.sub(r'\n\d+\s*$','',notes[i+1]).replace('המשך: ...','')
        n=N(body)
        if len(n)<8: continue
        tot+=1
        if n in src or N2(body) in src: continue
        k=14; idx=range(0,max(1,len(n)-k),7); r=sum(1 for j in idx if n[j:j+k] in src)/len(idx)
        if r<0.8: bad.append((pages[pi],notes[i],round(r,2),' '.join(body.split())[:150]))
P(f'## RASHI total {tot} not-in-this-masechta {len(bad)}')
for b in bad: P('  ',b)
# ---------- 2. hagahot quotes
raw=open('src/rmb_all.txt').read()+open('src/hal_all.txt').read()+open(S+'rosh.txt').read()
hs=N(raw)+'#'+N2(raw)
t=hdrline.sub('',open(PFX+'hag.txt').read()); t=re.sub(r'\n\d+\s*(?=\n@@)','',t)
flat=' '.join(t.split()); flat=re.sub(r'\.\.\. (@@\d+ )+\([א-ת]{1,2}\) המשך: \.\.\.',' ',flat)
hdr=r'(@@\d+|\([א-ת]{1,2}\) (?:מחלוקת|תוספת דין)|(?:ו?ה?רמב"ם (?:פוסק )?\(?הל\'[^:]{3,40}:\)?)|(?:ו?ה?רא"ש (?:פוסק )?\(?פ"[^:]{2,25}:\)?)|(?:טור [^:]{4,25}:)|(?:ולהלכה – [^:]{5,60}:)|(?:ובסי\' [^:]{1,8}:)|(?:ובסעי\' [^:]{1,8}:)|(?:ובפ"[^:]{2,14}:)|(?:ובהלכה [^:]{1,8}:)|(?:ו?רמ"א (?:או"ח )?סי\'[^:]{3,25}:)|(?:סעי\' [^:]{1,6}:)|וכו\')'
pg='?';bad=[];tot=0;last=''
for p in re.split(hdr,flat):
    if p is None: continue
    m=re.fullmatch(r'@@(\d+)',p)
    if m: pg=m.group(1); continue
    if re.fullmatch(hdr,p): last=p; continue
    q=p.replace('"',' ').strip(); q=re.sub(r'\((?:הגהת )?(?:ה?רמ"א|שו"ע)[^)]*\)\.?\'?$','',q).strip()
    n=N(q)
    if len(n)<10: continue
    tot+=1
    if n in hs or N2(q) in hs: continue
    k=12; idx=range(0,max(1,len(n)-k),6); r=sum(1 for j in idx if n[j:j+k] in hs)/len(idx)
    bad.append((pg,round(r,2),last,q[:230]))
P(f'## HAGAHOT quotes {tot} bad {len(bad)}')
for b in bad: P('  ',b)
nh=len(re.findall(r'\n\([א-ת]{1,2}\)\n(?:מחלוקת|תוספת דין)',open(PFX+'hag.txt').read())); P('hagahot count',nh)
# ---------- 3. Rif diff
def W(t):
    t=re.sub(r'<i class="footnote">.*?</i>',' ',t); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[\u0591-\u05c7]','',t).replace('״','"').replace('׳',"'")
    t=re.sub(r'\((ב?דף|שם|גי\'|בס"י|נ"א|ס"א)[^)]*\)',' ',t); t=re.sub(r'[^\u05d0-\u05ea"\' ]',' ',t)
    out=[]
    for w in t.split():
        if w in ("'",'"'):
            if out and w=="'": out[-1]+="'"
            continue
        w=w.strip('"')
        if w: out.append(w)
    res=[];i=0
    while i<len(out):
        w=out[i]
        if w in('ו','ד','כ','ל','ש','מ','ב','ה','וד','דכ','וכ','ול','וה','ומ','וב','וש','כד') and i+1<len(out): out[i+1]=w+out[i+1]
        else: res.append(w)
        i+=1
    return res
ours=open(PFX+'rif.txt').read(); ours=ours[ours.index('@@3'):]
ours=hdrline.sub('',ours); ours=re.sub(r'\[שו"ע[^\]]*\]','',ours); ours=re.sub(r'\[רמב"ם[^\]]*\]','',ours)
ours=re.sub(r'\([א-ת]{1,2}\)','',ours); ours=re.sub(r'@@\d+','',ours); ours=re.sub(r'^\s*[א-ת]{1,2}[.:]\s*$','',ours,flags=re.M); ours=re.sub(r'^(משנה|גמרא):\s*$','',ours,flags=re.M)
o=W(ours); s=W(open(S+'rif.txt').read())
open(PFX+'o.w','w').write('\n'.join(o)+'\n'); open(PFX+'s.w','w').write('\n'.join(s)+'\n')
d=subprocess.run(['diff',PFX+'s.w',PFX+'o.w'],capture_output=True,text=True).stdout
routine=collections.Counter(); P('## RIF DIFF (non-routine)')
for b in re.split(r'\n(?=\d)',d):
    ls=b.split('\n'); a=' '.join(x[2:] for x in ls[1:] if x.startswith('<')); c=' '.join(x[2:] for x in ls[1:] if x.startswith('>'))
    if len(a)>40 or len(c)>45: routine['long']+=1; continue
    if re.fullmatch(r"(דף )?[א-ל]{0,2}",a) and re.fullmatch(r"[א-ל]{0,2}( ?משנה)?",c): continue
    if a+"'"==c or a==c+"'" : continue
    if re.search(r'[א-ת] [א-ת]{1,2} [א-ת]{1,2} ',c) and len(c)>15: continue
    key=(a,c)
    simple={("גמ'",""),("מתני'",""),("ר'","רבי"),("כר'","כרבי"),("ור'","ורבי"),("לר'","לרבי"),("דר'","דרבי"),("בר'","ברבי"),("סליקו להו",""),("","משנה"),("","גמרא")}
    if key in simple or (a in('נכרי','נכרים','הנכרי','לנכרי','דנכרי','עובד כוכבים','עובדי כוכבים','העובד כוכבים','כותי','עכו"ם','לעכו"ם') ) : routine[key]+=1; continue
    m=re.match(r'(\d+)(?:,(\d+))?([acd])(\d+)',ls[0]); sp=int(m.group(1)); e=int(m.group(2) or sp); op=int(m.group(4))
    P(f'[{a} => {c}] SRC: {" ".join(s[max(0,sp-6):e+6])} || OURS: {" ".join(o[max(0,op-6):op+len(c.split())+5])}')
P('routine',dict((str(k),v) for k,v in routine.items()))
# ---------- 4. completeness flags
def clean(t):
    t=re.sub(r'<small>(.*?)</small>',r'\1',t); t=re.sub(r'<[^>]+>','',t); return ' '.join(t.split())
SA={}
for ch,fn in (('או"ח','src/sa_oc.txt'),('יו"ד','src/sa_יורה דעה.txt'),('חו"מ','src/sa_חושן משפט.txt'),('אה"ע','src/sa_אבן העזר.txt')):
    cur=None
    for line in open(fn):
        m=re.match(r'<h2>סימן ([א-ת]+)</h2>',line)
        if m: cur=gem(m.group(1)); continue
        line=re.sub(r'^<b>.*?</b><br>','',line); m=re.match(r'\(([א-ת]+)\) ?(.*)',line.strip())
        if m and cur: SA[(ch,cur,gem(m.group(1)))]=clean(m.group(2))
t=open(PFX+'rif.txt').read(); pg=None;refs=[];prev=[]
for l in t.split('\n'):
    m=re.match(r'@@(\d+)',l)
    if m: pg=int(m.group(1)); continue
    for mm in re.finditer(r'\[שו"ע([^\]·]*)',l):
        body=mm.group(1).replace("'",'')
        ch='או"ח'
        for part in re.split(r'[;,]',body):
            w=part.split()
            if w and w[0] in('יו"ד','חו"מ','אה"ע','או"ח'): ch=w[0]; w=w[1:]
            if len(w)>=2: last_s=gem(w[0]); refs.append((pg,ch,last_s,gem(w[1]),' '.join(prev[-4:])))
            elif len(w)==1 and 'last_s' in dir(): refs.append((pg,ch,last_s,gem(w[0]),' '.join(prev[-4:])))
    if l.strip() and not l.startswith('[') and not re.fullmatch(r'[\d.,:;]+',l.strip()): prev.append(l.strip())
h=' '.join(open(PFX+'hag.txt').read().split()); hrefs=set()
for m in re.finditer(r"סי(?:'|מן) ([א-ת\"]+) סעי(?:'|ף) ([א-ת\"]+)",h): hrefs.add((gem(m.group(1)),gem(m.group(2))))
flag=re.compile(r'הגה|ויש אומרים|וי"א|ויש מי ש|ויש חולק|ויש מתיר|ויש אוסר|ויש מחמיר|ויש מקיל|ויש מפרש|\(ויש')
seen=set(); n=0; P('## FLAGGED SEIFIM (rema / yesh omrim, no hagaha citing the seif)')
for pg,ch,si,se,ctx in refs:
    if (ch,si,se) in seen: continue
    seen.add((ch,si,se)); txt=SA.get((ch,si,se))
    if not txt or not flag.search(txt) or (si,se) in hrefs: continue
    n+=1; m=flag.search(txt); a=max(0,m.start()-200)
    P(f'### p{pg} {ch} {si}:{se}\nRIF: {ctx[-260:]}\nSA: {txt[a:a+650]}\n')
P('unique refs',len(seen),'flagged',n)
json.dump({'sims':sorted(set((c,s) for c,s,_ in seen))},open(PFX+'sims.json','w'),ensure_ascii=False)
# ---------- 5. Rosh mentions of Rif
raw=open(S+'rosh.txt').read(); per=None;sim=None;items=[]
cited=set()
for m in re.finditer(r'רא"ש (?:פוסק \()?פ"([א-ת]+) סי\' ([א-ת"]+)',h): cited.add((gem(m.group(1)),gem(m.group(2))))
P('## ROSH mentions of Rif')
for line in raw.split('\n'):
    m=re.match(r'<h2>פרק ([א-ת]+)</h2>',line)
    if m: per=gem(m.group(1)); continue
    m=re.match(r'<h3>(?:הלכה|סימן) ([א-ת]+)</h3>',line)
    if m: sim=gem(m.group(1)); continue
    txt=re.sub(r'<[^>]+>','',line)
    for mm in re.finditer(r'אלפס|רי"ף',txt):
        P(f'--- פ{per} סי{sim} {"[HAS]" if (per,sim) in cited else "[NO]"} :: {txt[max(0,mm.start()-150):mm.end()+280]}')
# ---------- 6. BY
sims={'אורח חיים':set(s for c,s,_ in seen if c=='או"ח'),'יורה דעה':set(s for c,s,_ in seen if c=='יו"ד')}
sig=re.compile(r'אבל הרי"ף|והרי"ף (?:כתב|פסק|השמיט|לא)|ולא כהרי"ף|דלא כהרי"ף|שלא כדברי הרי"ף|על הרי"ף|לדעת הרי"ף|דעת הרי"ף|ורי"ף|שהרי"ף|תמה|תימה|חולק|השיג')
chel=None;sim=None;out=[];lastk=(None,-999); P('## BEIS YOSEF')
for line in open('src/by.txt'):
    m=re.match(r'<h2>([^<]*)</h2>',line)
    if m: chel=m.group(1); continue
    m=re.match(r'<h3>סימן ([א-ת]+)</h3>',line)
    if m: sim=gem(m.group(1)); continue
    if sim not in sims.get(chel,()): continue
    txt=re.sub(r'<[^>]+>','',line)
    for mm in re.finditer(r'ה?רי"ף',txt):
        w=txt[max(0,mm.start()-200):mm.end()+240]
        if sig.search(w) and not (sim==lastk[0] and mm.start()-lastk[1]<300):
            P(f'[{chel[:1]}{sim}] {w}\n'); lastk=(sim,mm.start())
rep.close()
