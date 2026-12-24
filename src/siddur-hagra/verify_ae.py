# בדיקה חוזרת: כל שורת השוואה לאזור אליהו (ae/part_*.md) מול הסידור כפי שהוא עכשיו
import json,re,unicodedata as u
N=lambda s:u.normalize('NFD',s)
def nk(s):  # with nikud, no meteg/punct/taamim
    s=N(s); s=re.sub('[\u0591-\u05AF\u05BD\u05C0\u05C3]','',s); s=re.sub('[\u05BE\\-–]',' ',s)
    s=re.sub('[^\u05B0-\u05C7\u05D0-\u05EA ]','',s); return re.sub(' +',' ',s).strip()
def cs(s): return re.sub('[\u05B0-\u05C7]','',nk(s))
def cl(s): return re.sub('[וי]','',cs(s))  # ignore male/chaser
SEC={i:json.load(open(f'sec{i}.json')) for i in range(1,12)}
def text(i,f): return ' '.join(f(' / '.join(x) if isinstance(x,list) else x) for t,x in SEC[i])
T={f.__name__:{i:' '+text(i,f)+' ' for i in SEC} for f in (nk,cs,cl)}
ALL={k:' '.join(v.values()) for k,v in T.items()}
def chunks(s):
    s=re.sub(r'\([^)]*[A-Za-z][^)]*\)','',s)
    return [c.strip() for c in re.split('…|\\.\\.\\.',s) if len(cs(c).split())>=1 and cs(c)]
def has(f,txt,sec):
    cc=[f(c) for c in chunks(txt)]; cc=[c for c in cc if c]
    if not cc: return None
    src=T[f.__name__].get(sec,'') if sec else ALL[f.__name__]
    return all((' '+c+' ') in src or c in src for c in cc)
out={'diff_word':[],'diff_nikud':[],'instr':[],'missing':[],'extra':[],'order':[],'unclear':[],'same':0}
for P in 'ABCD':
    for l in open(f'ae/part_{P}.md'):
        l=l.strip()
        m=re.match(r'sec(\d+):(\d+)\S* \| AE (p\.\S+) \| OURS: (.*?) \| AE: (.*?) \| (\w+)(.*)$',l)
        if m:
            s=int(m[1]); pg=m[3]; ours,ae,ty,rest=m[4],m[5],m[6],m[7]
            if re.search('[A-Za-z]',ae) and not chunks(ae): out['unclear'].append(l); continue
            isinstr=not re.search('[\u05B0-\u05BC]',ae)
            if has(nk,ae,s) or has(nk,ae,None): out['same']+=1; continue
            if isinstr:
                if has(cs,ae,s) or has(cs,ae,None): out['same']+=1
                else: out['instr'].append((s,pg,ours,ae))
                continue
            if has(cs,ae,s) or has(cs,ae,None): out['diff_nikud'].append((s,pg,ours,ae,rest)); continue
            if has(cl,ae,s) or has(cl,ae,None): out['diff_nikud'].append((s,pg,ours,ae,rest+' (מלא/חסר)')); continue
            out['diff_word'].append((s,pg,ours,ae,rest)); continue
        if l.startswith('MISSING'):
            p=[x.strip() for x in l.split('|')]; txt=p[-1]
            r=has(cl,txt,None)
            if r: out['same']+=1
            else: out['missing'].append(l)
        elif l.startswith('NOT IN AE'):
            p=[x.strip() for x in l.split('|')]; txt=re.split(' — | \\(',p[-1])[0]
            r=has(cl,txt,None)
            if r is False: out['same']+=1
            else: out['extra'].append(l)
        elif l.startswith('ORDER'): out['order'].append(l)
        elif l.startswith('UNCLEAR'): out['unclear'].append(l)
if __name__=="__main__": json.dump(out,open('ae/verify.json','w'),ensure_ascii=False,indent=0)
if __name__=="__main__": print({k:(v if isinstance(v,int) else len(v)) for k,v in out.items()})
