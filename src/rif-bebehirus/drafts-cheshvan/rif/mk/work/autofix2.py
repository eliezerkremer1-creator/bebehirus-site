import re, subprocess, sys, os
# usage: autofix.py <dir> "<perek name>" "<perek word>" N  -- rebuild, push lines with off-page Rashi calls to next column
d, name, word, N = sys.argv[1:5]
src = os.path.join(d, 'rif%s.txt' % N)
for it in range(25):
    out = subprocess.run([os.path.join(d, 'make.sh'), name, word, N], capture_output=True, text=True).stdout
    print(out.strip().split('\n')[-2:])
    m = re.search(r"OFFPAGE (\[.*\])", out)
    bad = eval(m.group(1)) if m else []
    if not bad:
        print('CLEAN after', it); break
    c = bad[0][0]
    L = open(src, encoding='utf-8').read().split('\n')
    target = None
    if c.startswith('hm'):
        n = int(c[2:]); k = 0
        for i, ln in enumerate(L):
            if ln.startswith('%'):
                k += 1
                if k == n:
                    j = i - 1
                    while L[j].startswith(('%','@','&','#')) or not L[j].strip(): j -= 1
                    target = j; break
    else:
        n = int(c[1:])
        k = 0
        for i, ln in enumerate(L):
            if ln.startswith(('%', '&', '@')):
                continue
            groups = re.findall(r'(?:<<.*?>>)+', ln)
            if k + len(groups) >= n:
                target = i; break
            k += len(groups)
    if L[target].startswith('!'):
        print('already forced', target, L[target][:60]); break
    L[target] = '!' + L[target]
    print('force line', target + 1, L[target][:50])
    open(src, 'w', encoding='utf-8').write('\n'.join(L))
