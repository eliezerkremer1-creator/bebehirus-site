import re,sys
rif=open(sys.argv[1]).read(); rif=re.sub(r'<[^>]+>','',rif)
def n(s): return re.sub(r'\s+',' ',re.sub(r'[^א-ת" ]',' ',s.replace("''",'"'))).strip()
R=n(rif)
cur=''
for ln in open(sys.argv[2]):
    ln=ln.rstrip('\n')
    if ln.startswith('=='): cur=ln[3:]; continue
    dh,tx=ln[2:].split(' || ',1)
    d=n(dh)
    d2=re.sub(r'^(מתני|גמ) ','',d)
    if len(d2)>2 and d2 in R:
        print(f'[{cur}] {dh} || {tx[:int(sys.argv[3])]}')
