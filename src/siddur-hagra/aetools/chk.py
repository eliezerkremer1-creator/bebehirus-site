# usage: python3 chk.py file  -> checks OURS stretches exist in items; appends to part_B.md if all ok (with -a)
import json,sys,re,unicodedata
S={i:json.load(open(f'/home/claude/siddur/sec{i}.json')) for i in range(1,12)}
def item(ref):
    m=re.match(r'sec(\d+):(\d+)',ref.strip()); i,j=int(m[1]),int(m[2])
    x=S[i][j][1]; return x if isinstance(x,str) else ' / '.join(x)
ok=True
lines=open(sys.argv[1]).read().splitlines()
for L in lines:
    if L.startswith('sec') and '| OURS:' in L:
        ref=L.split('|')[0]; ours=L.split('| OURS:')[1].split('| AE:')[0].strip()
        it=unicodedata.normalize('NFD',item(ref)); o=unicodedata.normalize('NFD',ours)
        if o not in it: ok=False; print('NOT FOUND:',L[:80])
if ok and '-a' in sys.argv:
    with open('/home/claude/siddur/ae/part_B.md','a') as f: f.write('\n'.join(lines)+'\n')
    print('appended',len(lines))
