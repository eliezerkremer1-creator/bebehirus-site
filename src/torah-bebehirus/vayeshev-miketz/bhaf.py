import re,sys,html;sys.path.insert(0,'/home/claude/sp')
import tn
CID='haf';SRC='hz.txt';BOOK='זכריה';ZK='/home/claude/sp/zk'
def gem(s): return sum({'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}[c] for c in s)
DISP={'תהילים':'תהלים','ישעיהו':'ישעיה','ירמיהו':'ירמיה'}
strip=tn.strip
raw={};ch=None
for l in open(f'/home/claude/sp/tanach/{BOOK}.txt',encoding='utf8'):
    m=re.match(r'<h2>פרק (.*?)</h2>',l)
    if m: ch=m.group(1).strip();continue
    m=re.match(r'\((.*?)\) (.*)',l)
    if m and ch:
        t=re.sub(r'<span class="mam-spi[^>]*>.*?</span>','',m.group(2));t=re.sub(r'<small>.*?</small>','',t);t=re.sub(r'<[^>]+>','',t)
        t=html.unescape(t).replace(' ',' ').replace('\xa0',' ').replace('ֽ','').replace('ׇ','ָ')
        t=t.replace(chr(0x34f),'').replace(' '+chr(0x5c0)+' ',' ')
        t=re.sub(r'\[([^\]]+)\]\s*\([^)]*\)',r'\1',t);t=re.sub(r'\([^)]*\)\s*\[([^\]]+)\]',r'\1',t)
        raw[(ch,m.group(1).strip())]=re.sub(r'\s+',' ',t).strip()
onk={};ch=None
for l in open(f'{ZK}/יונתן.txt',encoding='utf8'):
    m=re.match(r'<h2>פרק (.*?)</h2>',l)
    if m: ch=m.group(1).strip();continue
    m=re.match(r'\((.*?)\) (.*)',l)
    if m and ch: onk[(ch,m.group(1))]=re.sub('<[^>]+>','',m.group(2)).strip()
cur=None;CH=None;errs=[]
def ref(m):
    bk,c,p,w=m.group(1),m.group(2),m.group(3),m.group(4)
    try: q=tn.P(bk,c,p,w)
    except SystemExit as e:
        errs.append(str(e)[:230]);return ''
    if bk==BOOK:
        if c==CH: d=('לעיל' if gem(p)<gem(cur) else 'להלן')+' פסוק '+p
        else: d=('לעיל' if gem(c)<gem(CH) else 'להלן')+f' {c}, {p}'
    else: d=f'{DISP.get(bk,bk)} {c}, {p}'
    return f'"{q}" ({d})'
RX=r'\{([^|{}]+)\|([^|{}]+)\|([^|{}]+)\|([^{}]+)\}'
INTRO=open('hz_intro.txt',encoding='utf8').read().strip()
INTRO=re.sub(RX,lambda m:'"'+tn.P(m.group(1),m.group(2),m.group(3),m.group(4))+'" ('+DISP.get(m.group(1),m.group(1))+' '+m.group(2)+', '+m.group(3)+')',INTRO)
out=[f'<h2 class="ch" id="{CID}">הפטרת שבת חנוכה · זכריה</h2>','<p class="intro">'+INTRO.replace('\n',' ')+'</p>']
blocks=re.split(r'\n(?=@)',open(SRC,encoding='utf8').read().strip())
prevch=None
for bl in blocks:
    L=bl.split('\n');hd=L[0][1:].split(' |');CH,cur=hd[0].split();al=hd[1] if len(hd)>1 else None
    if CH!=prevch:
        out.append(f'<h2 class="ch" id="{CID}{gem(CH)}">זכריה · פרק {CH}</h2>');prevch=CH
    toks=raw[(CH,cur)].replace('־','־ ').split(' ');i=0;parts=[]
    for ln in L[1:]:
        w,rest=ln.split('|',1)
        want=w.split();got=[];start=i
        while len(got)<len(want):
            if i>=len(toks): errs.append(f'{CH} {cur}: ran out at {w}');break
            sub=strip(toks[i].replace(chr(0x5be),' ').replace('׃','')).split();got+=sub;i+=1
        if got!=want: errs.append(f'{CH} {cur}: {want} != {got}')
        bt=' '.join(toks[start:i]).replace('־ ','־')
        m=re.match(r'^(.*?)((?:⟦.*⟧)?)([,.:;?!]*)$',rest,re.S);txt,note,punct=m.groups()
        txt=re.sub(RX,ref,txt);note=re.sub(RX,ref,note)
        if txt: parts.append(f'<b>{bt}</b> <span class="ex">– {txt}{note}{punct}</span>')
        else: parts.append(f'<b>{bt}</b>{note}{punct}')
    if i!=len(toks): errs.append(f'{CH} {cur}: leftover {toks[i:]}')
    n=gem(CH)*100+gem(cur)
    out.append(f'@{CID}-{n}'+(f' |{al}' if al else '')+f'\nBI <span class="pn">{cur}</span>'+' '.join(parts)+' \nTG '+onk[(CH,cur)])
NM={'רש״י':'רשי','אבן עזרא':'אבן עזרא','רד״ק':'רדק','מצודת דוד':'מצודת דוד','מצודת ציון':'מצודת ציון'}
def norm(s): return re.sub(r'[^א-ת]','',strip(re.sub('<[^>]+>','',s)))
txts={k:norm(open(f'{ZK}/{v}.txt',encoding='utf8').read()) for k,v in NM.items()}
body='\n'.join(out)
for note in re.findall(r'⟦(.*?)⟧',body):
    for m in re.finditer(r'(רש״י|אבן עזרא|רד״ק|מצודת דוד|מצודת ציון)(?: \([^)]*\))?: ((?:"[^"]*"(?:, )?)+)',note):
        for q in re.findall(r'"([^"]*)"',m.group(2)):
            if norm(q) not in txts[m.group(1)]: errs.append(f'QUOTE {m.group(1)}: {q}')
print('\n'.join(errs) or 'ALL OK');print(len(blocks),'pesukim',body.count('⟦'),'notes')
if not errs or '--force' in sys.argv:
    s=open('src.txt',encoding='utf8').read()
    k=s.find(f'<h2 class="ch" id="{CID}">')
    if k>=0: s=s[:k]
    s=s.rstrip('\n')+'\n'+body+'\n'
    open('src.txt','w',encoding='utf8').write(s)
