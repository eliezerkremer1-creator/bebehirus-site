# מחדש את רשימת הפתיחות של כל הספר: לשון הדפוס → הנוסח הנדפס אצלנו, לגוף ולהערות, בלי להסתמך על הרשימות הישנות
import re,difflib,os,sys,json,collections
SH='haigulim tanta akudim nekudim brudim atik arich aba zeir rapach anach leida muchin tzelem iburim melachim partzufim nukva yaakov rachel hearot onaah'.split()
def rd(f): return open(f,encoding='utf8').read()
n=lambda w:re.sub(r'[^א-ת"\']','',w.replace('״','"').replace('׳',"'").replace('ֵ',''))
def clean(t):
    t=re.sub(r'@@L@@(.*?)@@',' ',t); t=re.sub(r'@@\w+@@|@@/S@@',' ',t); t=re.sub(r'^##.*$','',t,flags=re.M); return t
def toks(t): return [w for w in clean(t).replace('־',' ').split() if n(w)]
def align(A,B):
    a=[n(x).strip('\'"') if not re.search('["\']',n(x)) else n(x) for x in A]; b=[n(x).strip('\'"') if not re.search('["\']',n(x)) else n(x) for x in B]
    return difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes()
out=[]
for s in SH:
    P=[]
    if os.path.exists(f'{s}/text.txt'): P.append((s,f'{s}/text.txt',f'{s}/inyan.txt'))
    for q in ('eifa-print.txt',):
        if os.path.exists(f'{s}/{q}'): P.append((s+'/eifa',f'{s}/{q}',f'eifa/{s}.txt'))
    if s=='rapach': P=[(s,'chk/rapach-text.txt',f'{s}/inyan.txt'),(s+'/eifa','chk/rapach-eifa.txt',f'eifa/{s}.txt')]
    for k,x,y in P:
        A,B=toks(rd(x)),toks(rd(y)); m=0
        for o,i1,i2,j1,j2 in align(A,B):
            if o=='equal': continue
            out.append((k,' '.join(A[i1:i2]),' '.join(B[j1:j2]),' '.join(B[max(0,j1-6):j1]),' '.join(B[j2:j2+7]),i2-i1,j2-j1)); m+=1
        print(k,len(A),len(B),m)
json.dump(out,open('chk/pairs.json','w'),ensure_ascii=False)
c=collections.Counter((a,b) for _,a,b,*_ in out); print(len(out),len(c))
print('no print:',[s for s in SH if not os.path.exists(f'{s}/text.txt')],[s for s in SH if not os.path.exists(f'{s}/eifa-print.txt')])
