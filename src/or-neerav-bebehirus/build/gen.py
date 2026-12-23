import re,sys
T=open('/home/claude/work/orneerav.txt',encoding='utf8').read().split('\n')
def perek(name):
    i=T.index('<h2>'+name+'</h2>'); j=i+1
    while j<len(T) and not T[j].startswith('<h2>'): j+=1
    return [x for x in T[i+1:j] if x.strip()]
AB=[(r'ח"ו','חס ושלום'),(r'ע"ה','עליו השלום'),(r'בס"ד','בסייעתא דשמיא'),(r'(?<![א-ת])ב"ה(?![א-ת])','בעזרת ה\''),(r'בע"ה','בעזרת ה\''),
    (r'ת"ת','תפארת'),(r'רבותינו ז"ל','רבותינו זכרונם לברכה'),(r'ע"י','על ידי'),(r'כח"ב','כתר חכמה בינה'),(r'הנ"ל','הנזכרות לעיל'),
    (r'עכ"ל','עד כאן לשונו'),(r"ית'",'יתברך'),(r'הקב"ה','הקדוש ברוך הוא'),(r'קב"ה','קודשא בריך הוא'),(r'קוב"ה','קודשא בריך הוא'),(r'יהו"ה','הוי"ה'),
    (r'\((?:שער|זהר|זוהר|תיקו|תקו)[^)]*\)\s*',''),(r'  +',' ')]
def prep(s,subs):
    for a,b in subs:
        if a not in s: continue
        s=s.replace(a,b)
    for a,b in AB: s=re.sub(a,b,s)
    return re.sub(r'^[,\s]+','',s.strip())
def split(p,minlen=24):
    segs=[x for x in re.split(r'(?<=[,.:])\s+',p) if x]
    out=[];pend=''
    for s in segs:
        s=(pend+' '+s).strip() if pend else s; pend=''
        if len(s)<minlen:
            if s[-1] in '.:' and out: out[-1]+=' '+s
            else: pend=s
        else: out.append(s)
    if pend:
        if out: out[-1]+=' '+pend
        else: out.append(pend)
    return out
def gen(spec):
    L=open(spec,encoding='utf8').read().split('\n')
    out=[]; i=0
    while i<len(L):
        l=L[i]
        if l.startswith('PEREK '):
            pid,ptitle,src,skip=l[6:].split('|'); out.append(f'## {pid}|{ptitle}')
            subs=[];dirs=[];pre=[];post=[];mode='pre'; i+=1
            while i<len(L) and not L[i].startswith('PEREK ') and not L[i].startswith('RAW'):
                x=L[i]; i+=1
                if not x.strip(): continue
                if x.startswith('SUB '): a,b=x[4:].split('=>'); subs.append((a,b))
                elif x[:2] in('H ','G ','T ','X ','N ') and ' | ' in x: k,rest=x[0],x[2:]; a,b=rest.split(' | ',1); dirs.append([k,a,b,False])
                elif x=='BODY': mode='post'
                else: (pre if mode=='pre' else post).append(x)
            paras=[prep(p,subs) for p in perek(src)[int(skip):]]
            usedsub=set(a for a,b in subs if any(a in p for p in perek(src)))
            for a,b in subs:
                if a not in usedsub: print('!! SUB not found:',a)
            lines=[]
            for p in paras:
                for s in split(p): lines.append(s)
            out+=pre
            res=[]
            for s in lines:
                heads=[d for d in dirs if d[0]=='H' and not d[3] and d[1] in s]
                for d in heads: res.append('# '+d[2]); d[3]=True
                for d in dirs:
                    if d[0]=='X' and not d[3] and d[1] in s: res.append(d[2]); d[3]=True
                tor=[d for d in dirs if d[0]=='T' and not d[3] and d[1] in s]
                if tor:
                    for d in tor: d[3]=True
                    res.append('@@'+'|'.join(d[2] for d in tor)+' :: '+s)
                else: res.append(s)
                for d in dirs:
                    if d[0] in 'GN' and not d[3] and d[1] in s: res.append(('> ' if d[0]=='G' else '! ')+d[2]); d[3]=True
            for d in dirs:
                if not d[3]: print('!! anchor not found:',d[0],d[1])
            if res and not res[0].startswith('# '): print('!! first line has no heading')
            out+=res+post
        elif l.startswith('RAW'):
            i+=1
            while i<len(L) and not L[i].startswith('PEREK '): out.append(L[i]); i+=1
        else:
            out.append(l); i+=1
    return '\n'.join(out)
if __name__=='__main__':
    if sys.argv[1]=='show':
        for n,p in enumerate(perek(sys.argv[2])[int(sys.argv[3]):]):
            for s in split(prep(p,[])): print(s)
            print('--')
    else:
        open(sys.argv[2],'w',encoding='utf8').write(gen(sys.argv[1]))
