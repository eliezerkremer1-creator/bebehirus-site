import sys,re,os
D='/home/claude/sp/mef'
def strip(s): return re.sub('[֑-ׇ]','',s)
def get(name,ch,ps,book='בראשית'):
    L=open(f'{D}/{name}.txt',encoding='utf8').read().split('\n')
    out=[];inb=True;c=p=None
    multi=any(l.startswith('<h2>') and 'בראשית' in l for l in L[:50]) or name in('בכור שור','חזקוני','הכתב והקבלה')
    cb=None
    for l in L:
        m=re.match(r'<h(\d)>(.*?)</h\d>',l)
        if m:
            t=strip(m.group(2)).strip()
            if t in('בראשית','שמות','ויקרא','במדבר','דברים'): cb=t
            elif t.startswith('פרק '): c=t[4:].strip()
            elif t.startswith('פסוק '): p=t[5:].strip()
            continue
        if c==ch and p==ps and (cb in(None,book)): out.append(l)
    return '\n'.join(out)
if __name__=='__main__':
    ch,ps=sys.argv[1],sys.argv[2]
    names=sys.argv[3:] or ['אונקלוס','רשי','רשבם','אבן עזרא','בכור שור','רדק','רמבן','חזקוני','ספורנו','הכתב והקבלה','מלבים','העמק דבר']
    for n in names:
        t=get(n,ch,ps)
        if t.strip(): print(f'## {n}\n{strip(re.sub("<[^>]+>","",t))}\n')
