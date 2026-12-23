import re,sys,html
base=open('/home/claude/tur/build/tur670_a4.html').read()
head=base[:base.index('<div class="page content">')]
p670=base[base.index('<div class="page content">'):base.index('<div class="page"></div>')]
back=base[base.index('<!-- 4: back -->'):]
head=head.replace('סימן תר״ע – דברים האסורים והמותרים בחנוכה','סימנים תר״ע – תרע״א')
head=head.replace('</style>','.sa .ln.cont{}\n.content.cont .top{margin-top:1mm}\n</style>')
def brk(s): return re.sub(r'\[([^\]]*)\]',r'<span class="br">[\1]</span>',s)
def tur_line(t):
    if '@@' in t:
        a,m=t.split('@@'); return f'<p class="ln">{a.strip()} <span class="mm">({m.strip()})</span></p>'
    return f'<p class="ln">{t}</p>'
def biur(t):
    out=[]
    for seg in t.split('|||'):
        if '||' in seg:
            a,s=seg.split('||'); out.append(f'{a.strip()} <span class="src">({s.strip()})</span>.')
        else: out.append(seg.strip()+'.')
    return '<div class="biur">'+' '.join(out)+'</div>'
NUMS=['א','ב','ג','ד','ה','ו','ז','ח','ט','י','י״א','י״ב','י״ג','י״ד','ט״ו','ט״ז','י״ז','י״ח','י״ט','כ']
def build(path,first_num):
    pages=[];cur=None;siman=''
    for raw in open(path).read().split('\n'):
        if raw.startswith('#SIMAN'): siman=raw[6:].strip(); continue
        if raw.startswith('#PAGE'):
            cur={'groups':[],'sa':[[]],'mode':'tur','h':None,'run':None}; pages.append(cur); continue
        if raw.startswith('#RUN'): cur['run']=raw[4:].strip(); continue
        if raw.startswith('#T '): cur['groups'].append(('#T',raw[3:].strip())); continue
        if raw.startswith('#G'):
            g=raw[2:].strip(); cur['groups'].append((None if g=='-' else g,[[]])); continue
        if raw.startswith('#SA'): cur['mode']='sa'; continue
        if cur['mode']=='tur':
            units=cur['groups'][-1][1]
            if not raw.strip():
                if units[-1]: units.append([])
            elif raw.startswith('L '): units[-1].append(tur_line(raw[2:]))
            elif raw.startswith('B '): units[-1].append(biur(raw[2:]))
        else:
            u=cur['sa']
            if not raw.strip():
                if u[-1]: u.append([])
            elif raw.startswith('H '):
                if cur['h'] is None and not any(u) and siman: cur['h']=raw[2:]
                else:
                    if u[-1]: u.append([])
                    u[-1].append(f'<div class="sahead">{raw[2:]}</div>'); u.append([])
            elif raw.startswith('S '):
                m=re.match(r'\((.)\) (.*)',raw[2:]); u[-1].append(f'<p class="ln"><span class="seif">({m.group(1)})</span> {brk(m.group(2))}</p>')
            elif raw.startswith('L '): u[-1].append(f'<p class="ln">{brk(raw[2:])}</p>')
            elif raw.startswith('R '):
                t=brk(raw[2:]); t=re.sub(r'^הגה:',r'<span class="hg">הגה:</span>',t); u[-1].append(f'<p class="rema">{t}</p>')
    out=''
    for i,p in enumerate(pages):
        tur=''
        for g,units in p['groups']:
            if g=='#T':
                tur+=f'<div class="siman tsub">סימן {units}</div>'; continue
            body=''.join('<div class="unit">'+''.join(u)+'</div>' for u in units if u)
            if g: tur+=f'<div class="grp g{g}"><div class="brk"></div><div class="glab">שולחן ערוך<br><b>סעיף {g}</b></div>{body}</div>'
            else: tur+=f'<div class="grp nog">{body}</div>'
        sa=''.join('<div class="unit">'+''.join(u)+'</div>' for u in p['sa'] if u)
        title=f'<div class="siman">סימן {siman}</div><div class="hil">הלכות חנוכה</div>' if (i==0 and siman) else ''
        sah=f'<div class="sahead">{p["h"]}</div>' if p['h'] else ''
        out+=f'''<div class="page content{'' if i==0 else ' cont'}">
  <div class="runhead"><span>טור שולחן ערוך בבהירות</span><span>הלכות חנוכה · {p['run'] or ('סימן '+siman)}</span></div>
  {title}
  <div class="top"><div class="sec"><span class="tag">טור</span><span class="rule"></span></div>
  <div class="tur">{tur}</div></div>
  <div class="bottom"><div class="sabox sa"><div class="sec"><span class="tag sa">שולחן ערוך</span><span class="rule"></span></div>{sah}{sa}</div></div>
  <div class="num">{NUMS[first_num+i]}</div>
</div>
'''
    return out,len(pages)
INK='''
.grp,.grp[class*=" g"]{background:none!important}
.sabox{background:none!important}
.grp{min-height:10mm}.tsub{margin:1.5mm 0 1.5mm!important;font-size:13pt!important}.sa .sahead{margin-top:1.5mm}.glab{line-height:1.15!important}
.cover,.back{background:#fff!important;color:#14284b!important}
.cover h1{color:#14284b!important}.cover .beh,.cover .bsd,.back .slogan{color:#7a5a12!important}
.cover .sub,.cover .sub2,.cover .desc,.back .mail,.back .mail span{color:#14284b!important}
.cover .frame,.cover .frame2{border-color:#7a5a12!important}
.sec .tag{background:none!important;color:#14284b;border:1.2pt solid #14284b}
.sec .tag.sa{color:#7a2e1f;border-color:#7a2e1f}
</style>'''
head=head.replace('עם מראי מקומות וביאורים קצרים<br>','<br>עם מראי מקומות וביאורים קצרים על פי הבית יוסף ושאר המפרשים<br>')
assert 'על פי הבית יוסף' in head
head=head.replace('סימנים תר״ע – תרע״א','סימנים תר״ע – תרפ״ד').replace('</style>',INK,1)
body='';num=2
for sm in ['671','672','673','674','675','rest']:
    h,n=build(f'/home/claude/tur/eh/data/{sm}.txt',num); body+=h; num+=n
total=2+(num-2)+1
pad='<div class="page"></div>\n'*((-total)%4)
open(sys.argv[1],'w').write(head+p670+body+pad+back)
