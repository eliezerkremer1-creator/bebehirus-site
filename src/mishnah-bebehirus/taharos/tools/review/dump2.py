import re,io,sys
sl=sys.argv[1]; pk=[int(x) for x in sys.argv[2:]]
s=io.open('/home/claude/mishnah-rav/taharos/%s/index.html'%sl,encoding='utf8').read()
for p in pk:
    k=1
    while True:
        m=re.search(r'id="p%d-m%d">(.*?)</section>'%(p,k),s,re.S)
        if not m: break
        h=m.group(1)
        g=re.search(r'<p class="guf">(.*?)</p>',h,re.S).group(1)
        g=re.sub(r'<span class="g">(.*?)</span>',r'{\1}',g); g=re.sub('<[^>]+>','',g); g=re.sub(u'[\u0591-\u05c7]','',g)
        i=h.find('ראשי תיבות'); r=h[i:]; r=r[r.find('</p>'):]
        r=re.sub(r'<b class="dh">(.*?)</b>',r' ‖\1 ',r)
        r=re.sub(r'<span class="dk">(.*?)</span>',r'[[\1]]',r); r=re.sub('<[^>]+>','',r); r=re.sub(r'\s+',' ',r)
        # show only light text (what is NOT in the guf), cut long stretches
        parts=re.split(r'(\[\[.*?\]\])',r); out=''
        for x in parts:
            if x.startswith('[['): out+='•'
            else: out+= x if len(x)<220 else x[:200]+'…'
        print("## %d:%d\nG: %s\nL: %s"%(p,k,g.strip(),out.strip())); k+=1
