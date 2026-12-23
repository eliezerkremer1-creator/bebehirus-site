import re,sys,os,difflib,glob
P=re.compile(r'[^\u05d0-\u05ea\u05f3\u05f4״׳"\'0-9A-Za-z ]')
def words(path):
    tur=[];sa=[];refs=[];bl=[];insa=False
    for ln in open(path,encoding='utf8'):
        ln=ln.rstrip('\n')
        if ln.startswith('#SA'): insa=True; continue
        if ln.startswith('#'): continue
        if insa:
            m=re.match(r'^[SLR] ?(.*)',ln)
            if m: sa+=P.sub(' ',m.group(1)).split()
        else:
            if ln.startswith('L '):
                t=ln[2:]; r=''
                if '@@' in t: t,r=t.split('@@',1)
                tur+=P.sub(' ',t).split(); refs.append(r.strip())
            elif ln.startswith('B '): bl.append(ln)
    return tur,sa,refs,bl
tot={}
for part in sys.argv[1:]:
    new=sorted(glob.glob(f'{part}/data/*.txt'))
    for f in new:
        o='/tmp/pbk/'+f
        if not os.path.exists(o): print('NOBK',f); continue
        a=words(o); b=words(f)
        for nm,x,y in (('TUR',a[0],b[0]),('SA',a[1],b[1])):
            if x!=y:
                sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
                for tag,i1,i2,j1,j2 in sm.get_opcodes():
                    if tag!='equal':
                        print(f'{f} {nm}: [{" ".join(x[i1:i2])}] -> [{" ".join(y[j1:j2])}]')
                        tot[part+nm]=tot.get(part+nm,0)+1
        if sorted(a[2])!=sorted(b[2]): print(f,'REFS differ', set(a[2])^set(b[2])); tot[part+'REF']=tot.get(part+'REF',0)+1
        if a[3]!=b[3]:
            d=[(p,q) for p,q in zip(a[3],b[3]) if p!=q]
            print(f,'B differ',len(a[3]),len(b[3]),d[:3]); tot[part+'B']=tot.get(part+'B',0)+1
print(tot)
