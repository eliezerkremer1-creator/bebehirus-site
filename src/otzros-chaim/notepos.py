# for each note: page of its mark and page where the note begins (the note must begin on the same page or the next)
import sys,re,subprocess
pdf,ks=sys.argv[1],sys.argv[2:]
t=subprocess.run(['pdftotext',pdf,'-'],capture_output=True,text=True).stdout.split('\f')
n=lambda s:re.sub(r'[^א-ת]','',s)
P=[n(x) for x in t]
far=[];st=0
for k in ks:
    E={}
    for p in open(f'eifa/{k}.txt',encoding='utf8').read().split('\n\n'):
        m=re.match(r'\s*@@L@@(.*?)@@(.*)',p,re.S)
        if m: E[m[1]]=n(m[2])[:40]
    for l in open(f'{k}/marks.txt',encoding='utf8'):
        if '\t' not in l: continue
        a,b=l.rstrip('\n').split('\t'); b=n(b.split('|')[0] or b.replace('|',''))
        mp=next((i for i in range(st,len(P)) if b in P[i]),None)
        np=next((i for i in range(mp or st,len(P)) if E[a][:28] in P[i][len(P[i])//6:] ),None)
        if mp is None or np is None: far.append((k,a,mp and mp+1,np and np+1)); continue
        st=mp
        if np-mp>1: far.append((k,a,mp+1,np+1))
print(len(far),far[:25])
