import re,glob,os,sys
part=sys.argv[1]  # eh|cm
def norm(s):
    s=re.sub(r'[\u0591-\u05C7]','',s.replace('\u05be',' '))
    s=s.replace('״','').replace('"','')
    return re.sub(r'\s+',' ',s).strip()
bad=[]
fs=sorted(glob.glob(f'{part}/data/*.txt'))
for f in fs:
    b=f'/tmp/bk_{part}/data/'+os.path.basename(f)
    if not os.path.exists(b): bad.append((f,'nobk'));continue
    def parts(p):
        t=open(p).read().split('\n')
        i=next((k for k,l in enumerate(t) if l.startswith('#SA')),len(t))
        tur=' '.join(l[2:].split(' @@ ')[0] for l in t[:i] if l.startswith('L '))
        return norm(tur),'\n'.join(t[i:])
    a,sa=parts(f); c,sb=parts(b)
    if a!=c: bad.append((f,'tur'))
    if sa!=sb: bad.append((f,'sa'))
    for l in open(f):
        if re.search(r'&[a-z]+;',l): bad.append((f,'ent'))
        if l.startswith('B ') and l.count('||')>1 and '|||' not in l: bad.append((f,'B||'))
print(len(fs),'files; problems:',bad)
