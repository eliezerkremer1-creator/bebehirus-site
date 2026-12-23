import re,sys
sys.path.insert(0,'/home/claude/rif/shabbos/p19')
from weasyprint import HTML
from chk import check
h=open(sys.argv[1],encoding='utf-8').read()
c=[0]
def rep(m):
    c[0]+=1; return '<sup class="rc" id="c%d">'%c[0]
h=re.sub(r'<sup class="rc">',rep,h)
doc=HTML(string=h,base_url=sys.argv[1]).render()
print('pages',len(doc.pages)); print('OFFPAGE',check(doc))
