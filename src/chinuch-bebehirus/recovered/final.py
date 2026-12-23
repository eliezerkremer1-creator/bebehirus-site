import json,re
def fin(v):
    d=json.load(open(f'raw_{v}.json')); hag=iter(d['hag']); var=iter(d['var']); out=[]
    for l in d['lines']:
        l=re.sub('\x04(\\s*)\x03',r'\1',l); l=re.sub('\x06\\s*\x05',' ',l)
        l=re.sub("\x03(.*?)\x04(\\s*וְגוֹ'\\s*)?\x05\\((.*?)\\)\x06",lambda m:'[['+m.group(1).strip()+'|'+m.group(3)+']]'+(" וְגוֹ'" if m.group(2) else ''),l)
        l=re.sub('\x03(.*?)\x04',lambda m:'[['+m.group(1).strip()+']]',l)
        l=re.sub('\x05(.*?)\x06',r'(\1)',l)
        l=re.sub('‹\\((.*?)\\)›',r'‹\1›',l).replace('›‹',' ')
        l=re.sub('\x07\\[?(.*?)\\]?\x08',r' ^^\1',l)
        after=[]
        def call(m):
            c=m.group(1)
            if c.startswith('('):
                h=next(hag); t,_,r=h[1].partition('|'); after.append('%'+t.strip()+'|'+r.strip().strip('()')); return '‡'
            n=next(var); return '{{'+n[1].strip()+'}}'
        l=re.sub('\x01(.*?)\x02',call,l)
        l=re.sub(' +',' ',l).rstrip()
        l=re.sub(r'( \^\^[^‡{]*?)((?:‡|\{\{.*?\}\})+)$',r'\2\1',l)
        out.append(l); out+=after
    txt='\n'.join(out).strip()+'\n'
    open(f'vol_{v}.txt','w').write(txt)
    open(f'vol_{v}_index_pages.txt','w').write('\n'.join('%d\t%s'%(p,re.sub('[\x01-\x08]','',t)) for p,t in d['other']))
    return txt
for v in 'אבג':
    t=fin(v); print(v,len(t),t.count('###'),t.count('[['),t.count('^^'),t.count('‹'),t.count('{{'),t.count('\n%'),len(re.findall('[\x01-\x08]',t)))
