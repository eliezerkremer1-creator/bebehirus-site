import sys,re
# usage: s85.py file phrase [ctx] [max]
fn=sys.argv[1]; k=sys.argv[2]; ctx=int(sys.argv[3]) if len(sys.argv)>3 else 120; mx=int(sys.argv[4]) if len(sys.argv)>4 else 5
def strip(s): return ''.join(c for c in s if not ('֑'<=c<='ׇ'))
def notaam(s): return ''.join(c for c in s if not ('֑'<=c<='֯' or c=='ֽ'))
k=strip(k.replace('\u05BE',' '))
lines=open('c85/'+fn+'.txt',encoding='utf-8').read().split('\n')
hdr=['','']
n=0
for ln in lines:
    ln=ln.replace('\u05BE',' ').replace('&nbsp;',' '); sl=strip(ln)
    if re.match(r'^(פרק|דף) ',sl) and len(sl)<20: hdr[0]=sl
    m=re.match(r'^\((\S+)\)',sl)
    if m: hdr[1]=m.group(1)
    j=sl.find(k)
    if j>=0:
        n+=1
        # map back
        idx=[i for i,c in enumerate(ln) if not ('֑'<=c<='ׇ')]
        a=idx[max(0,j-ctx)] if idx else 0; b=idx[min(len(idx)-1,j+len(k)+ctx)]
        
        while b+1<len(ln) and '\u0591'<=ln[b+1]<='\u05C7': b+=1
        print('##',hdr[0],hdr[1],'::',notaam(ln[a:b+1]).replace('&nbsp;',' '))
        if n>=mx: break
if n==0: print('NOT FOUND')
