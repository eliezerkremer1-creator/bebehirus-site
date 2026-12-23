import sys,re
t=re.sub(r'<[^>]*>','',sys.stdin.read())
idx=[i for i,c in enumerate(t) if not ('֑'<=c<='ׇ')]
s=''.join(t[i] for i in idx)
k=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
j=s.find(k)
print(t[idx[max(0,j-a)]:idx[min(len(idx)-1,j+b)]])
