import re,sys
cache={}
def chk(m,pat):
    if m not in cache: cache[m]=open(f'/home/claude/tur/eh/src/plain_{m}.txt').read().split('\n')
    L=cache[m]; res=[]; d=''
    for l in L:
        h=re.match(r'<h2>(.*?)</h2>',l)
        if h: d=h.group(1)
        if re.search(pat,l) and d not in res: res.append(d)
    print(f'{m} | {pat} => {res}')
for line in sys.stdin:
    line=line.strip()
    if line: m,p=line.split('|',1); chk(m.strip(),p.strip())
