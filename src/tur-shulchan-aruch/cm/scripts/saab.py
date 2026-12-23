import re,sys
for f in sys.argv[1:]:
    s=open(f).read(); s=s[s.index('#SA'):]
    for ln in s.split('\n'):
        if ln[:2] not in ('S ','L ','R '): continue
        t=re.sub(r'\([^)]*\)|\[[^\]]*\]','',ln[2:])
        for m in re.finditer(r'\S*[א-ת][״׳]\S*',t):
            w=m.group(0)
            if re.fullmatch(r'\(?[א-ת]{1,3}[״׳][א-ת]?\)?[:.,]?',w) and not re.search('״[א-ת]{2}',w): 
                if len(re.sub(r'[^א-ת]','',w))<=3: continue
            print(f.split('/')[-1],w,'|',t[max(0,m.start()-25):m.end()+15])
