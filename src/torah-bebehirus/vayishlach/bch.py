import re,sys,html;sys.path.insert(0,'/home/claude/sp')
import tn,mef
CH=sys.argv[1];CID=sys.argv[2];SRC=sys.argv[3]
def gem(s): return sum({'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}[c] for c in s)
DISP={'תהילים':'תהלים','ישעיהו':'ישעיה','ירמיהו':'ירמיה'}
strip=tn.strip
# pasuk tokens with taamim
raw={}
ch=None
for l in open('/home/claude/sp/tanach/בראשית.txt',encoding='utf8'):
    m=re.match(r'<h2>פרק (.*?)</h2>',l)
    if m: ch=m.group(1).strip();continue
    m=re.match(r'\((.*?)\) (.*)',l)
    if m and ch==CH:
        t=re.sub(r'<span class="mam-spi[^>]*>.*?</span>','',m.group(2));t=re.sub(r'<small>.*?</small>','',t);t=re.sub(r'<[^>]+>','',t)
        t=html.unescape(t).replace(' ',' ').replace('\xa0',' ').replace('ֽ','').replace('ׇ','ָ')
        t=t.replace(chr(0x34f),'').replace(' '+chr(0x5c0)+' ',' ')
        t=re.sub(r'\[([^\]]+)\]\s*\([^)]*\)',r'\1',t)
        raw[m.group(1).strip()]=re.sub(r'\s+',' ',t).strip()
# onkelos
onk={}
t=open('/home/claude/sp/mef/אונקלוס.txt',encoding='utf8').read()
a=t.index(f'<h2>פרק {CH}</h2>');b=t.index('<h2>',a+5)
for l in t[a:b].split('\n'):
    m=re.match(r'\((.*?)\) (.*)',l)
    if m: onk[m.group(1)]=re.sub(r'\s*\((ס"א|נ"א)[^)]*\)','',re.sub('<[^>]+>','',m.group(2))).strip()
cur=None
def ref(m):
    bk,c,p,w=m.group(1),m.group(2),m.group(3),m.group(4)
    try: q=tn.P(bk,c,p,w)
    except SystemExit as e:
        errs.append(str(e)[:230]);return ''
    if bk=='בראשית':
        if c==CH: d=('לעיל' if gem(p)<gem(cur) else 'להלן')+' פסוק '+p
        else: d=('לעיל' if gem(c)<gem(CH) else 'להלן')+f' {c}, {p}'
    else: d=f'{DISP.get(bk,bk)} {c}, {p}'
    return f'"{q}" ({d})'
out=[f'<h2 class="ch" id="{CID}">פרק {CH}</h2>'];errs=[]
blocks=re.split(r'\n(?=@)',open(SRC,encoding='utf8').read().strip())
for bl in blocks:
    L=bl.split('\n');hd=L[0][1:].split(' |');cur=hd[0];al=hd[1] if len(hd)>1 else None
    toks=raw[cur].split(' ');i=0;parts=[]
    for ln in L[1:]:
        w,rest=ln.split('|',1)
        want=w.split();got=[];start=i
        while len(got)<len(want):
            if i>=len(toks): errs.append(f'{cur}: ran out at {w}');break
            sub=strip(toks[i].replace(chr(0x5be),' ').replace('׃','')).split();got+=sub;i+=1
        if got!=want: errs.append(f'{cur}: {want} != {got}')
        bt=' '.join(toks[start:i])
        m=re.match(r'^(.*?)((?:⟦.*⟧)?)([,.:;?!]*)$',rest,re.S);txt,note,punct=m.groups()
        txt=re.sub(r'\{([^|{}]+)\|([^|{}]+)\|([^|{}]+)\|([^{}]+)\}',ref,txt)
        note=re.sub(r'\{([^|{}]+)\|([^|{}]+)\|([^|{}]+)\|([^{}]+)\}',ref,note)
        txt=txt.replace('〔','<span class="hs">(').replace('〕',')</span>')
        if txt: parts.append(f'<b>{bt}</b> <span class="ex">– {txt}{note}{punct}</span>')
        else: parts.append(f'<b>{bt}</b>{note}{punct}')
    if i!=len(toks): errs.append(f'{cur}: leftover {toks[i:]}')
    n=gem(cur)
    out.append(f'@{CID}-{n}'+(f' |{al}' if al else '')+f'\nBI <span class="pn">{cur}</span>'+' '.join(parts)+' \nTG '+onk[cur])
# quote check
NM={'רש״י':'רשי','רשב״ם':'רשבם','אבן עזרא':'אבן עזרא','בכור שור':'בכור שור','רד״ק':'רדק','רמב״ן':'רמבן','חזקוני':'חזקוני','ספורנו':'ספורנו','הכתב והקבלה':'הכתב והקבלה','מלבי״ם':'מלבים','העמק דבר':'העמק דבר'}
def norm(s): return re.sub(r'[^א-ת]','',strip(re.sub('<[^>]+>','',s)))
txts={k:norm(open(f'/home/claude/sp/mef/{v}.txt',encoding='utf8').read()) for k,v in NM.items()}
onkn=norm(' '.join(onk.values()))
body='\n'.join(out)
for note in re.findall(r'⟦(.*?)⟧',body):
    for m in re.finditer(r'(רש״י|רשב״ם|אבן עזרא|בכור שור|רד״ק|רמב״ן|חזקוני|ספורנו|הכתב והקבלה|מלבי״ם|העמק דבר|אונקלוס)(?: \([^)]*\))?: ((?:"[^"]*"(?:, )?)+)',note):
        for q in re.findall(r'"([^"]*)"',m.group(2)):
            src=onkn if m.group(1)=='אונקלוס' else txts[m.group(1)]
            if norm(q) not in src: errs.append(f'QUOTE {m.group(1)}: {q}')
print('\n'.join(errs) or 'ALL OK');print(len(blocks),'pesukim',body.count('⟦'),'notes')
if not errs or '--force' in sys.argv:
    s=open('src.txt',encoding='utf8').read()
    k=s.find(f'<h2 class="ch" id="{CID}">')
    if k>=0:
        e=s.find('<h2 class="ch"',k+5)
        s=s[:k]+body+'\n'+(s[e:] if e>=0 else '')
    else: s=s.rstrip('\n')+'\n'+body+'\n'
    open('src.txt','w',encoding='utf8').write(s)
