import json,re,unicodedata
def cl(s): return re.sub(r'\s+',' ',re.sub(r'[^\u05d0-\u05ea ]','',unicodedata.normalize('NFD',s.replace('\u05be',' ')))).strip()
F=json.load(open('notes/final.json')); RAW={d['id']:d for d in json.load(open('notes/raw.json'))}
SEC={i:json.load(open(f'sec{i}.json')) for i in range(1,12)}
def it(s,j):
    if 0<=j<len(SEC[s]):
        e=SEC[s][j]; x=e[1] if isinstance(e[1],str) else ' / '.join(e[1]); return f'{e[0]}:{cl(x)[:26]}'
    return '-'
blocks={}
for f in F: blocks.setdefault(f['block'],[]).append(f)
for b,fs in blocks.items():
    d=RAW[b]
    if 'idx' in d:
        s,j,pos=d['sec'],d['idx'],d['pos']
        print(f"B{b} n{len(fs)} {pos} s{s}:{j} c{d['conf']} | {it(s,j-1)} ‖ >{it(s,j)}< ‖ {it(s,j+1)} || {fs[0]['txt'][:45]}")
    else:
        print(f"B{b} n{len(fs)} ?? {d['anchor'][:40]} [{d['head'][:40]}] || {fs[0]['txt'][:45]}")
