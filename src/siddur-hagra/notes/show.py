import json,sys
N=json.load(open('notes/raw.json')); MR={int(k):v for k,v in json.load(open('notes/mr.json')).items()}
SEC={i:json.load(open(f'sec{i}.json')) for i in range(1,12)}
def it(s,j):
    if 0<=j<len(SEC[s]):
        e=SEC[s][j]; x=e[1] if isinstance(e[1],str) else ' / '.join(e[1]); return f'{e[0]}:{x[:28]}'
    return '-'
a,b=int(sys.argv[1]),int(sys.argv[2])
for d in N:
    if not a<=d['id']<=b: continue
    loc=''
    if 'idx' in d:
        s,j=d['sec'],d['idx']; loc=f"{d['pos']} s{s}:{j}c{d['conf']} [{it(s,j-1)} ‖ {it(s,j)} ‖ {it(s,j+1)}]"
    else: loc='?? '+d['anchor'][:50]
    print(f"#{d['id']} {d['pg'][3:]} {loc}\n  {d['txt']}")
    for g in dict.fromkeys(d['mr']):
        if d.get('mrbest',(0,0))[1]<.85 or len(MR[g])>len(d['txt'])*1.3: print(f"   MR{g}: {MR[g][:420]}")
