import re,html,sys
T='/home/claude/sp/tanach'
_c={}
def strip(s): return re.sub('[\u0591-\u05c7\u034f\u200c\u200d]','',s)
def book(b):
    if b in _c: return _c[b]
    d={};ch=None
    for l in open(f'{T}/{b}.txt',encoding='utf8'):
        m=re.match(r'<h2>פרק (.*?)</h2>',l)
        if m: ch=m.group(1).strip();continue
        m=re.match(r'\((.*?)\) (.*)',l)
        if m and ch:
            t=m.group(2)
            t=re.sub(r'<span class="mam-spi[^>]*>.*?</span>','',t)
            t=re.sub(r'<small>.*?</small>','',t)
            t=re.sub(r'<[^>]+>','',t); t=html.unescape(t).replace(' ',' ').replace('\xa0',' ')
            d[(ch,m.group(1).strip())]=t.strip()
    _c[b]=d;return d
def clean(t):
    t=re.sub('[\u034f\u200c\u200d]','',t)
    t=re.sub('[֑-ֽ֯׀׃]','',t).replace('־',' ')
    t=re.sub(r'\s+',' ',t).strip().replace('\u05c7','\u05b8')
    return t
def P(b,ch,ps,plain=None):
    """nikud text (no taamim) of the words `plain` inside the pasuk"""
    t=clean(book(b)[(ch,ps)])
    w=t.split()
    if not plain: return ' '.join(w)
    pw=plain.split();sw=[strip(x) for x in w]
    for i in range(len(w)-len(pw)+1):
        if sw[i:i+len(pw)]==pw:
            r=' '.join(w[i:i+len(pw)])
            return re.sub('י[\u05b0]?ה[\u05b9]?ו[\u05b8\u05b4]ה','ה׳',r)
    raise SystemExit(f'NOT FOUND {b} {ch},{ps}: {plain} || {" ".join(sw)}')
if __name__=='__main__': print(P(*sys.argv[1:]))
