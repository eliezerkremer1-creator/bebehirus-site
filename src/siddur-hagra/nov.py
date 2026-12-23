import json,re,collections,unicodedata as u
V='ְ-ׇֻ'
def scan():
    C=collections.Counter(); S=collections.defaultdict(set)
    for i in range(1,12):
        for j,(t,x) in enumerate(json.load(open(f'sec{i}.json'))):
            if t not in('t','small','pasuk','big','poem'): continue
            xs=x if isinstance(x,str) else ' '.join(x)
            xs=u.normalize('NFD',re.sub('<[^>]+>',' ',xs))
            xs=re.sub('[֑-ֽ֯]','',xs)
            for w in re.findall('[א-תְ-ׇ]+',xs):
                if not re.search('['+V+']',w): continue
                L=re.findall('([א-ת])([ְ-ׇ]*)',w)
                for k,(c,m) in enumerate(L[:-1]):
                    if c in 'אהוי': continue
                    if re.search('['+V+']',m): continue
                    nxt=L[k+1]
                    if nxt[0]=='ו' and not re.search('[ְ-ָֻ]',nxt[1]): continue
                    if nxt[0]=='ש' and 'ׁ' in nxt[1]: continue
                    C[w]+=1; S[w].add(i); break
    return C,S
if __name__=='__main__':
    C,S=scan(); print(len(C))
    open('/tmp/nov.txt','w').write('\n'.join(f'{w}:{n}:{"".join(map(str,sorted(S[w])))}' for w,n in C.most_common(400)))
