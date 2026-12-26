import json,re,sys
L=json.load(open('chk/split.json',encoding='utf8')); nn=lambda s:re.sub(r'[.,:;()\[\]?!]','',s)
def show(a,bs=None,mx=99):
    n=0
    for k,x,b,p,q in L:
        if nn(x)==a and (bs is None or nn(b) in bs):
            n+=1
            if n<=mx: print(f'{a}|{k}| {p} «{b}» {q}')
