import re,unicodedata
def norm(t):
    t=re.sub(r'&[a-z]+;',' ',t)
    t=re.sub('[֑-ֽ֯׀׃]','',t)
    t=t.replace('־',' ').replace('ׇ','ָ').replace('ֺ','ֹ')
    t=t.replace("ה'",'יְהֹוָה').replace('אֱלֹקֶיךָ','אֱלֹהֶיךָ').replace('אֱלֹקֵי','אֱלֹהֵי')
    t=unicodedata.normalize('NFC',t)
    return re.sub(r'\s+',' ',t)
corp={}
for b in ['ויקרא','בראשית','דברים','ישעיהו','ירמיהו','תהילים','הושע','במדבר']:
    corp[b]=norm(open('src/'+b+'.txt').read())
allc=' '.join(corp.values())
# plus non-tanach quotes
others={}
import glob
for f in glob.glob('src/*.txt'):
    others[f]=None
s=open('out/m_185_209.txt').read()
for line in s.split('\n'):
    if line.startswith('pasuk '):
        for seg in line[6:].split('...'):
            seg=seg.strip()
            if not seg: continue
            ok = norm(seg) in allc
            print('PASUK',ok,seg)
