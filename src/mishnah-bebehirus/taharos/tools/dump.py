import io,re,sys
h=io.open('/home/claude/mishnah-rav/taharos/%s/index.html'%sys.argv[1],encoding='utf8').read()
for a in re.findall(r'<section class="m" id="(p\d+-m\d+)">(.*?)</section>',h,re.S):
    if len(sys.argv)>2 and not a[0].startswith(tuple('p%s-'%x for x in sys.argv[2:])): continue
    print(a[0],re.sub('[\u0591-\u05c7]','',re.sub('<[^>]+>','',re.search(r'<p class="guf">(.*?)</p>',a[1],re.S).group(1))))
    print('   LT:',' || '.join(re.findall(r'<span class="lt">(.*?)</span>',a[1])))
