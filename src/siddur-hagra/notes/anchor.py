# מחשב עוגנים (לפי טקסט) לכל גוש הערות, ומסנן כפילויות מול הערות שכבר בסידור
import json,re,unicodedata
def cl(s): return re.sub(r'\s+',' ',re.sub(r'[^\u05d0-\u05ea ]','',unicodedata.normalize('NFD',s.replace('\u05be',' ')))).strip()
def tx(e): return cl(e[1] if isinstance(e[1],str) else ' / '.join(e[1]))
F=json.load(open('notes/final.json')); RAW={d['id']:d for d in json.load(open('notes/raw.json'))}
SEC={i:json.load(open(f'sec{i}.json')) for i in range(1,12)}
OV={}
for l in open('notes/over.txt'):
    p=l.rstrip('\n').split('|')
    if len(p)==4: OV[int(p[0])]=(int(p[1]),p[2],p[3])
exist=[]
for i in SEC:
    for e in SEC[i]:
        if e[0]=='note': exist.append(set(zip(*(lambda w:(w,w[1:],w[2:]))(tx(e).split()))))
def sh(t): w=cl(t).split(); return set(zip(w,w[1:],w[2:]))
out=[]; skipped=[]
def anchor(b):
    if b in OV:
        s,pos,key=OV[b]
        if pos=='end': return dict(sec=s,pos='end')
        ty=None
        if ':' in key: ty,key=key.split(':',1)
        for j,e in enumerate(SEC[s]):
            if (not ty or e[0]==ty) and cl(key) in tx(e): return mk(s,pos,j)
        raise SystemExit(f'override not found {b} {key}')
    d=RAW[b]
    if 'idx' not in d: return None
    s,j,pos=d['sec'],d['idx'],d['pos']
    if pos in('at','inside'): pos='after'
    if j<0: j,pos=0,'after'
    if j>=len(SEC[s]): return dict(sec=s,pos='end')
    return mk(s,pos,j)
def mk(s,pos,j):
    e=SEC[s][j]; k=tx(e)[:60]; occ=sum(1 for x in SEC[s][:j] if x[0]==e[0] and tx(x)[:60]==k)
    return dict(sec=s,pos=pos,type=e[0],key=k,occ=occ)
for f in F:
    a=anchor(f['block'])
    if not a: skipped.append(('noanchor',f['id'],f['txt'][:50])); continue
    s=sh(f['txt'])
    ov=max((len(s&x)/max(1,len(s)) for x in exist),default=0)
    if ov>=.42: skipped.append(('dup%.2f'%ov,f['id'],f['txt'][:60])); continue
    out.append(dict(id=f['id'],txt=f['txt'],**a))
json.dump(out,open('ae_notes.json','w'),ensure_ascii=False,indent=0)
print(len(out),'notes;',len(skipped),'skipped')
for x in skipped: print(x)
