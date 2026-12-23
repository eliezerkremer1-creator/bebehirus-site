import re,collections,json,difflib,sys
def pages(f):
    t=open(f).read(); t=re.sub('[\u200e\u200f\u202a-\u202e]','',t)
    return [' '.join(' '.join(reversed(l.split())) for l in p.split('\n')) for p in t.split('\f')]
SC={'37956':pages('sc/37956.txt'),'37957_1':pages('sc/37957_1.txt')}
PG={'rh':('37956',[96,97]),'yo':('37956',[395]),'su':('37956',[688,689,690]),'be':('37957_1',[115,116,117]),'ta':('37957_1',[331,332]),'mg':('37957_1',[486,487,488]),'mk':('37957_1',[678,679,680,681])}
CL=str.maketrans({'כ':'ב','ד':'ל','ר':'ל','ח':'ה','ת':'ה','ס':'מ','ם':'מ','ן':'ו','ך':'ל','ף':'פ','ץ':'צ','ט':'מ','נ':'ג'})
def nrm(w): return re.sub(r'[^\u05d0-\u05ea]','',w).translate(CL)
only=sys.argv[1:] 
for k,(vol,pg) in PG.items():
    if only and k not in only: continue
    b=open(f'm/{k}_kz.txt').read(); b=re.sub(r'@@\d+|המשך: \.\.\.|\.\.\.','',b); bw=b.split()
    s=' '.join(SC[vol][p-1] for p in pg); sw=[x for x in s.split()]
    sm=difflib.SequenceMatcher(None,[nrm(x) for x in sw],[nrm(x) for x in bw],autojunk=False)
    tab=collections.defaultdict(list)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        seg=sw[i1:i2]
        if any('״' in x or '"' in x for x in seg) and i2-i1<=4 and j2-j1<=12:
            key=' '.join(x.strip('.:,[]()') for x in seg if '״' in x or '"' in x)
            tab[key].append((' '.join(bw[j1:j2]),' '.join(sw[max(0,i1-4):i2+3]),' '.join(bw[max(0,j1-4):j2+3])))
    print('=======',k,len(sw),len(bw),round(sm.ratio(),2))
    for key,v in sorted(tab.items()):
        c=collections.Counter(x[0] for x in v)
        print(key,'→',dict(c))
    json.dump({a:v for a,v in tab.items()},open(f'sc/{k}_abbr.json','w'),ensure_ascii=False)
