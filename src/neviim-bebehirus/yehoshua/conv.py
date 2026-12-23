import re,sys
SUP=re.compile(r'<sup><a href="#(c\d+)-n(\d+)" class="fr">\d+</a></sup>')
def parse(h):
    a=h.index('<h2 class="ch"'); b=h.index('</div></main>')
    head,body,tail=h[:a],h[a:b],h[b:]
    out=[]
    for l in body.split('\n'):
        if l.startswith('<h2'): out.append(l); continue
        if not l.strip(): out.append(l); continue
        m=re.match(r'<section class="ps" id="(c\d+-\d+)" data-pid="\1">(<div class="aliyah">(.*?)</div>)?<div class="bi">(.*?)</div><div class="tg">(.*?)</div>(<ol class="notes">(.*?)</ol>)?</section>$',l)
        assert m,l[:200]
        pid,_,al,bi,tg,_,nl=m.groups()
        notes={}
        if nl:
            for n,t in re.findall(r'<li id="c\d+-n(\d+)"><b>\d+</b> (.*?)</li>',nl): notes[n]=t
        used=[]
        def rep(mm): used.append(mm.group(2)); return '⟦'+notes[mm.group(2)]+'⟧'
        bi2=SUP.sub(rep,bi)
        assert sorted(used,key=int)==sorted(notes,key=int) and used==sorted(used,key=int),pid
        out.append(f'@{pid}'+(f' |{al}' if al else '')+'\nBI '+bi2+'\nTG '+tg)
    return head,'\n'.join(out),tail
def gen(head,src,tail):
    res=[];cnt={}
    L=src.split('\n');i=0
    while i<len(L):
        l=L[i]
        if l.startswith('@'):
            hd=l[1:].split(' |');pid=hd[0];al=hd[1] if len(hd)>1 else None
            bi=L[i+1][3:];tg=L[i+2][3:];i+=3
            c=pid.split('-')[0];notes=[]
            def rep(mm):
                cnt[c]=cnt.get(c,0)+1;n=cnt[c];notes.append((n,mm.group(1)))
                return f'<sup><a href="#{c}-n{n}" class="fr">{n}</a></sup>'
            bi=re.sub(r'⟦(.*?)⟧',rep,bi)
            s=f'<section class="ps" id="{pid}" data-pid="{pid}">'+(f'<div class="aliyah">{al}</div>' if al else '')+f'<div class="bi">{bi}</div><div class="tg">{tg}</div>'
            if notes: s+='<ol class="notes">'+''.join(f'<li id="{c}-n{n}"><b>{n}</b> {t}</li>' for n,t in notes)+'</ol>'
            res.append(s+'</section>')
        else: res.append(l);i+=1
    return head+'\n'.join(res)+tail
if __name__=='__main__':
    if sys.argv[1]=='parse':
        h=open(sys.argv[2],encoding='utf8').read();head,src,tail=parse(h)
        open('head.html','w',encoding='utf8').write(head);open('tail.html','w',encoding='utf8').write(tail);open('src.txt','w',encoding='utf8').write(src)
        assert gen(head,src,tail)==h;print('roundtrip OK',src.count('\n@')+1,'pesukim',src.count('⟦'),'notes')
    else:
        o=gen(open('head.html',encoding='utf8').read(),open('src.txt',encoding='utf8').read(),open('tail.html',encoding='utf8').read())
        open(sys.argv[2],'w',encoding='utf8').write(o);print('written',len(o))
