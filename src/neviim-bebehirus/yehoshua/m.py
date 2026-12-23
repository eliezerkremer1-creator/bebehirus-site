import sys,re
D='/home/claude/sp/yehoshua/mef'
def strip(s): return re.sub('[֑-ׇ]','',s)
def get(name,ch,ps):
    out=[];c=p=None
    for l in open(f'{D}/{name}.txt',encoding='utf8').read().split('\n'):
        m=re.match(r'<h(\d)>(.*?)</h\d>',l)
        if m:
            t=strip(m.group(2)).strip()
            if t.startswith('פרק '): c=t[4:].strip();p=None
            elif t.startswith('פסוק '): p=t[5:].strip()
            continue
        m=re.match(r'\((.*?)\) (.*)',l)
        if m and name=='יונתן':
            if c==ch and m.group(1).strip()==ps: out.append(m.group(2))
            continue
        if c==ch and p==ps: out.append(l)
    return '\n'.join(out)
if __name__=='__main__':
    ch=sys.argv[1]; pss=sys.argv[2].split(','); names=sys.argv[3:] or ['יונתן','רשי','רדק','רלבג','מצודת דוד','מצודת ציון','מלבים']
    for ps in pss:
        print(f'######## {ch},{ps}')
        for n in names:
            t=get(n,ch,ps)
            if t.strip(): print(f'## {n}\n{strip(re.sub("<[^>]+>","",t))}\n')
