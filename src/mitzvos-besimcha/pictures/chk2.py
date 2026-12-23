import re,glob,unicodedata
def strip(t):
    t=re.sub(r'&[a-z]+;',' ',t)
    t=re.sub('[֑-ׇ]','',t.replace('־',' '))
    t=t.replace("ה'",'יהוה').replace('אלקי','אלהי').replace('אלקיך','אלהיך')
    t=re.sub(r'[^א-ת ]',' ',t)
    return re.sub(r'\s+',' ',t).strip()
def vnorm(t):
    t=re.sub('[֑-ֽ֯׀]','',t).replace('־',' ').replace('ׇ','ָ').replace('ֺ','ֹ')
    t=t.replace("ה'",'יְהֹוָה')
    t=re.sub(r'[^ְ-ׇא-ת ]',' ',t)
    return re.sub(r'\s+',' ',unicodedata.normalize('NFC',t)).strip()
P=''; V=''
for f in glob.glob('src/*.txt'):
    t=open(f).read(); P+=' '+strip(t); V+=' '+vnorm(t)
P+=' '+strip(open('chin/m/'+'185.txt').read())
for i in range(185,210): 
    t=open('chin/m/%03d.txt'%i).read(); P+=' '+strip(t)
s=open("out/m_185_209.txt").read(); s=re.sub(r"([\u05D0-\u05EA\u05B0-\u05C7])\"([\u05D0-\u05EA\u05B0-\u05C7])",r"\1״\2",s); s=re.sub(r"<span class=r>[^<]*</span>","",s)
for line in s.split('\n'):
    if line.startswith(('pasuk','name','pref','@n','img','parsha','sens')): continue
    for q in re.findall(r'"([^"]+)"',line):
        if len(q)<4 or re.match(r'^[א-ת]+$',q): continue
        for seg in q.split('...'):
            seg=seg.strip(' –')
            if len(seg)<3: continue
            sp=strip(seg)
            if not sp: continue
            okp = (' '+sp+' ') in (' '+P+' ') or sp in P
            okv = vnorm(seg) in V
            print(('OK ' if okp else '?? ')+('V ' if okv else '- ')+seg)
