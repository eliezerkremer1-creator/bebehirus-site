import re,sys
for i,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    l=re.sub(r'<<[^|>]*\|[^>]*>>','',l.rstrip('\n'))
    l=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'"\1"',l)
    if l.strip(): print(i,l)
