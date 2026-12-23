import re,sys,html,os;sys.path.insert(0,'/home/claude/sp')
import tn
BOOK='יהושע';MD='/home/claude/sp/yehoshua/mef'
CH=sys.argv[1];SRC=sys.argv[2]
def gem(s): return sum({'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}[c] for c in s)
CID='c%d'%gem(CH)
DISP={'תהילים':'תהלים','ישעיהו':'ישעיה','ירמיהו':'ירמיה'}
TORAH=['בראשית','שמות','ויקרא','במדבר','דברים']
strip=tn.strip
raw={};ch=None
for l in open(f'/home/claude/sp/tanach/{BOOK}.txt',encoding='utf8'):
    m=re.match(r'<h2>פרק (.*?)</h2>',l)
    if m: ch=m.group(1).strip();continue
    m=re.match(r'\((.*?)\) (.*)',l)
    if m and ch==CH:
        t=re.sub(r'<span class="mam-spi[^>]*>.*?</span>','',m.group(2));t=re.sub(r'<small>.*?</small>','',t);t=re.sub(r'<[^>]+>','',t)
        t=html.unescape(t).replace(' ',' ').replace('\xa0',' ').replace('ֽ','').replace('ׇ','ָ')
        t=t.replace(chr(0x34f),'').replace(' '+chr(0x5c0)+' ',' ')
        t=re.sub(r'\*\([^)]*\)','',t)
        t=re.sub(r'\([^)]*\)\s*\[([^\]]+)\]',r'\1',t);t=re.sub(r'\[([^\]]+)\]\s*\([^)]*\)',r'\1',t)
        raw[m.group(1).strip()]=re.sub(r'\s+',' ',t).strip()
onk={};ch=None
for l in open(f'{MD}/יונתן.txt',encoding='utf8'):
    m=re.match(r'<h2>פרק (.*?)</h2>',l)
    if m: ch=m.group(1).strip();continue
    m=re.match(r'\((.*?)\) (.*)',l)
    if m and ch==CH: onk[m.group(1).strip()]=re.sub('<[^>]+>','',m.group(2)).strip()
cur=None;errs=[]
def ref(m):
    bk,c,p,w=m.group(1),m.group(2),m.group(3),m.group(4)
    nq=bk.startswith('!');bk=bk.lstrip('!')
    try: q=tn.P(bk,c,p,w)
    except (SystemExit,KeyError) as e:
        errs.append(('REF '+str(e))[:230]);return ''
    if bk==BOOK:
        if c==CH: d=('לעיל' if gem(p)<gem(cur) else 'להלן')+' פסוק '+p
        else: d=('לעיל' if gem(c)<gem(CH) else 'להלן')+f' {c}, {p}'
    else: d=f'{DISP.get(bk,bk)} {c}, {p}'
    return f'{q} ({d})' if nq else f'"{q}" ({d})'
RX=r'\{([^|{}]+)\|([^|{}]+)\|([^|{}]+)\|([^{}]+)\}'
out=[f'<h2 class="ch" id="{CID}">פרק {CH}</h2>']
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
        txt=re.sub(RX,ref,txt);note=re.sub(RX,ref,note)
        note=note.replace('〔','<span class="hs">').replace('〕','</span>')
        if txt and not bt: parts.append(f'<span class="ex">{txt}{note}{punct}</span>')
        elif txt: parts.append(f'<b>{bt}</b> <span class="ex">– {txt}{note}{punct}</span>')
        else: parts.append(f'<b>{bt}</b>{note}{punct}')
    if i!=len(toks): errs.append(f'{cur}: leftover {toks[i:]}')
    out.append(f'@{CID}-{gem(cur)}'+(f' |{al}' if al else '')+f'\nBI <span class="pn">{cur}</span>'+' '.join(parts)+' \nTG '+onk[cur])
NM={'רש״י':'רשי','רד״ק':'רדק','רלב״ג':'רלבג','מצודת דוד':'מצודת דוד','מצודת ציון':'מצודת ציון','מלבי״ם':'מלבים','תרגום יונתן':'יונתן','אברבנאל':'אברבנאל'}
def norm(s): return re.sub(r'[^א-ת]','',strip(re.sub('<[^>]+>','',s)))
txts={k:norm(open(f'{MD}/{v}.txt',encoding='utf8').read()) for k,v in NM.items()}
txts2={k:norm(re.sub(r'\([^()]*\)','',open(f'{MD}/{v}.txt',encoding='utf8').read())) for k,v in NM.items()}
body='\n'.join(out)
nchk=0
for note in re.findall(r'⟦(.*?)⟧',body):
    for m in re.finditer('('+'|'.join(NM)+r')(?: \([^)]*\))?: ((?:"[^"]*"(?:[,;] )?)+)',note):
        for q in re.findall(r'"([^"]*)"',m.group(2)):
            for part in re.split(r'\.\.\.|…',q):
                nq_=norm(re.sub(r'\s*\([^()]*\)','',part));nchk+=1
                if nq_ and nq_ not in txts[m.group(1)] and nq_ not in txts2[m.group(1)]: errs.append(f'QUOTE {m.group(1)}: {part}')
print('\n'.join(errs) or 'ALL OK');print(len(blocks),'pesukim',body.count('⟦'),'notes',nchk,'quotes checked')
if not errs or '--force' in sys.argv:
    s=open('src.txt',encoding='utf8').read() if os.path.exists('src.txt') else ''
    k=s.find(f'<h2 class="ch" id="{CID}">')
    if k>=0:
        e=s.find('<h2 class="ch"',k+5)
        s=s[:k]+body+'\n'+(s[e:] if e>=0 else '')
    else: s=(s.rstrip('\n')+'\n' if s.strip() else '')+body+'\n'
    open('src.txt','w',encoding='utf8').write(s)
