import sys,re,subprocess
from html.parser import HTMLParser
# report pages where a text column ends well above the other / footnote rule
def words(pdf):
    out=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout
    pages=[];cur=None
    for l in out.split('\n'):
        if '<page ' in l: cur=[];pages.append(cur)
        m=re.search(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*)</word>',l)
        if m and cur is not None: cur.append(tuple(map(float,m.groups()[:4]))+(m.group(5),))
    return pages
for pdf in sys.argv[1:]:
    P=words(pdf); res=[]
    for i,ws in enumerate(P[:-1]):
        body=[w for w in ws if w[1]>55 and w[3]<790 and (w[3]-w[1])>14.5]
        # footnote area: find first y where a word spans across middle (footnotes full width) ; approximate by font: use gap detection
        R=[w for w in body if w[0]>300]; L=[w for w in body if w[2]<295]
        if not R or not L: continue
        # footnotes are full width: words both sides at same y below columns; estimate columns bottom via largest vertical gap
        def bottom(col):
            return max(w[3] for w in col)
        rb,lb=bottom(R),bottom(L)
        if abs(rb-lb)>40: res.append((i+1,int(rb),int(lb)))
    print(pdf,res)
