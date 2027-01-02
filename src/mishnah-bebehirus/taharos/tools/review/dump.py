# compact review dump: guf (mishnah + {gloss}) and Rav with dark parts in [[ ]]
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
        g=re.sub(r'<span class="g">(.*?)</span>',r'{\1}',g); g=re.sub('<[^>]+>','',g)
        g=re.sub(u'[\u0591-\u05c7]','',g)
        i=h.find('ראשי תיבות'); r=h[i:]; j=r.find('</p>'); r=r[j:]
        r=re.sub(r'<(?:span|b|strong)[^>]*class="[^"]*(?:dk|dark|d)[^"]*"[^>]*>(.*?)</(?:span|b|strong)>',r'[[\1]]',r)
        r=re.sub('<[^>]+>','',r); r=re.sub(r'\s+',' ',r)
        print("## %d:%d\nG: %s\nR: %s"%(p,k,g.strip(),r.strip())); k+=1
