import re
M='[֑-ׇ]'
def pat(a):
    # regex matching a regardless of the order of combining marks
    out=[];i=0
    while i<len(a):
        c=a[i]
        if re.match(M,c):
            j=i
            while j<len(a) and re.match(M,a[j]): j+=1
            marks=a[i:j]; out.append('(?:'+'|'.join(map(re.escape,set(marks)))+'){%d}'%len(marks)); i=j
        else: out.append(re.escape(c)); i+=1
    return ''.join(out)
def rep(s,a,b,count=1):
    ms=list(re.finditer(pat(a),s))
    assert len(ms)==count,(a,len(ms))
    for m in reversed(ms): s=s[:m.start()]+b+s[m.end():]
    return s
