import re,json,sys
sys.path.insert(0,'/home/claude/work/src')
from v import verse
def parse(txt):
    out=[];blk=[];box=None;kin=None;keys=set()
    def flush():
        nonlocal blk
        if blk: out.append('<div class="blk">'+''.join(blk)+'</div>'); blk=[]
    for raw in txt.split('\n'):
        l=raw.rstrip()
        if not l: continue
        if box is not None:
            if l=='/B':
                h='<div class="box"><div class="bt">'+box['t']+'</div>'+''.join(box['p'])
                if box['o']: h+='<ol>'+''.join('<li>'+x+'</li>' for x in box['o'])+'</ol>'
                h+=''.join(box['p2'])+'</div>'; out.append(h); box=None
            elif l.startswith('P '): (box['p2'] if box['o'] else box['p']).append('<p>'+l[2:]+'</p>')
            elif l.startswith('1. '): box['o'].append(l[3:])
            else: raise Exception('box? '+l)
            continue
        if kin is not None:
            if l=='/K':
                out.append('<div class="box kin"><div class="bt">'+kin['t']+'</div><ul>'+''.join('<li>'+x+'</li>' for x in kin['i'])+'</ul></div>'); kin=None
            elif l.startswith('* '): kin['i'].append(l[2:])
            else: raise Exception('kin? '+l)
            continue
        if l.startswith('CH '):
            flush(); i,t,s=l[3:].split('|'); out.append(f'<h2 id="{i}" class="sp chl">{t}</h2>\n<p class="mmn chs">{s}</p>')
        elif l.startswith('## '):
            flush(); i,t=l[3:].split('|'); out.append(f'<h2 id="{i}">{t}</h2>')
        elif l.startswith('B: '): flush(); box={'t':l[3:],'p':[],'o':[],'p2':[]}
        elif l.startswith('K: '): flush(); kin={'t':l[3:],'i':[]}
        elif l.startswith('# '): flush(); out.append('<h3>'+l[2:]+'</h3>')
        elif l.startswith('T: '): out[-1]+='<div class="tag">'+l[3:]+'</div>'
        elif l.startswith('MM '): flush(); i,t,s=l[3:].split('|'); out.append(f'<h2 id="{i}" class="sp">{t}</h2>\n<p class="mmn">{s}</p>')
        elif l.startswith('MH '): t,s=l[3:].split('|'); out.append(f'<h3 class="mmh">{t}<small>{s}</small></h3>')
        elif l.startswith('MP '): out.append('<p class="mmp">'+l[3:]+'</p>')
        elif l.startswith('! '): blk.append('<div class="hgn">'+l[2:]+'</div>')
        elif l.startswith('>'):
            m=re.match(r'>@([^ ]+ [^ ]+(?: [^ ]+)?, [^ ]+) (.*)',l)
            if l.startswith('>@'):
                # key ends at first "ref" pattern: book ch, vs
                m=re.match(r'>@((?:[^,]+), \S+) (.*)',l); k=m.group(1); keys.add(k)
                blk.append(f'<div class="tr" data-tor="{k}">{m.group(2)}</div>')
            else: blk.append('<div class="tr">'+l[2:]+'</div>')
        elif l.startswith('@@'):
            k,t=l[2:].split(' :: ',1)
            for x in k.split('|'): keys.add(x)
            blk.append(f'<div class="ln" data-tor="{k}">{t}</div>')
        elif l.startswith('@'):
            m=re.match(r'@((?:[^,]+), \S+) (.*)',l); k=m.group(1); keys.add(k)
            blk.append(f'<div class="ln" data-tor="{k}">{m.group(2)}</div>')
        else: blk.append('<div class="ln">'+l+'</div>')
    flush(); return '\n'.join(out),keys
if __name__=='__main__':
    src=''.join(open(f,encoding='utf8').read()+'\n' for f in sys.argv[2:])
    html,keys=parse(src)
    p=open('/home/claude/work/page.html',encoding='utf8').read()
    m=re.search(r'(<script id="tordb" type="application/json">)(.*?)(</script>)',p,re.S)
    db=json.loads(m.group(2))
    for k in sorted(keys):
        if k not in db:
            b,rest=k.rsplit(' ',2)[0],k.rsplit(' ',2)[1:]
            ch=rest[0].rstrip(','); vs=rest[1]
            db[k]=verse(b,ch,vs); print('ADD',k,'|',db[k])
    p=p[:m.start(2)]+json.dumps(db,ensure_ascii=False)+p[m.end(2):]
    open('/home/claude/work/src/'+sys.argv[1]+'.html','w',encoding='utf8').write(html)
    open('/home/claude/work/src/page_db.html','w',encoding='utf8').write(p)
    print(len(html),html.count('class="ln"'),html.count('class="tr"'))
