import re,glob
D='src260/'
def plain(t):
    t=re.sub(r'<[^>]*>','',t); t=re.sub(r'&[a-z]+;',' ',t)
    t=re.sub('[֑-ׇ]','',t.replace('־',' '))
    t=t.replace('״','"').replace('׳',"'")
    t=re.sub(r'[^א-ת ]',' ',t)
    return re.sub(r'\s+',' ',t)
corp=''
for f in glob.glob(D+'*.txt'): corp+=' '+plain(open(f).read())
corp+=' '+plain(open('chin/ויקרא.txt').read())
def norm(q):
    q=q.replace("ה'",'יהוה').replace('אֱלֹקֵיהֶם','אלהיהם').replace('אֱלֹקָיו','אלהיו').replace('לֵאלֹקֵיהֶם','לאלהיהם').replace('לֵאלֹקָיו','לאלהיו').replace('אֱלֹקֶיךָ','אלהיך')
    return plain(q).strip()
var={'כל':'כל'}
s=open('out/m_260_284.txt').read()
for line in s.split('\n'):
    tag=line.split(' ')[0]
    if tag=='pasuk':
        for seg in line[6:].split('...'):
            n=norm(seg); print('PASUK',n in corp, seg[:60])
    if tag in('why','hal','q'):
        body=line.split('|')[0]
        for m in re.finditer(r'"([^"]+)"',body):
            n=norm(m.group(1))
            for seg in n.split('  '):
                pass
            parts=[p.strip() for p in re.split(r'\.\.\.',m.group(1))]
            ok=all(norm(p) in corp for p in parts if norm(p))
            if not ok: print('MISS',line[:20],'::',m.group(1))
