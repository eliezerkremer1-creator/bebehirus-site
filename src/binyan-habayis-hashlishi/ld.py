import re
def nk(s): return re.sub(r'[\u0591-\u05af\u05bd\u05bf\u05c0\u05c4\u05c5]','',s)
def plain(s): return re.sub(r'[\u0591-\u05C7]','',s)
def load(fn):
    out={};ch=ps=None
    for l in open('src/'+fn,encoding='utf8'):
        l=l.strip()
        t=re.sub(r'<[^>]+>','',l)
        m=re.match(r'<h[2-4]>פרק (\S+?)</h',l)
        if m: ch=m.group(1).replace('"','').replace("''",''); ps=None; continue
        m=re.match(r'<h[3-5]>פסוק (\S+?)</h',l)
        if m: ps=m.group(1).replace('"',''); continue
        if ch: 
            if ps is None:
                m=re.match(r'\((\S+?)\)\s*(.*)',t)
                if m: out.setdefault((ch,m.group(1)),[]).append(m.group(2)); continue
            out.setdefault((ch,ps),[]).append(t)
    return out
