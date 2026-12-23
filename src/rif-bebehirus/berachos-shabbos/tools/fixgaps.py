import os,re,subprocess,sys,json
R='/home/claude/rif'; N=sys.argv[1]; D=R if N=='1' else f'{R}/p{N}'
HEB="אבגדהוזחטיכלמנסעפצקרשת"
def heb(n): return HEB[n-1] if n<=22 else "כ"+HEB[n-21]
LET={heb(i):i for i in range(1,40)}
def gaps():
    out=subprocess.run(['python3',f'{R}/tools/gaps.py',f'{D}/body.pdf'],capture_output=True,text=True).stdout
    g=eval(out.split(' ',1)[1]); return g
def run(nm):
    src=f'{D}/rif{N}.txt'; t=open(src,encoding='utf-8').read(); open(src,'w',encoding='utf-8').write(re.sub(r'(?m)^!','',t))
    env=dict(os.environ,HG_NEWMODE=",".join(map(str,sorted(nm))))
    subprocess.run(['python3',f'{R}/p2/work_rr/fixoff.py',N],env=env,capture_output=True,text=True)
def hag_on(p):
    t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),f'{D}/body.pdf','-'],capture_output=True,text=True).stdout
    return {LET[m] for m in re.findall(r'\(([א-ת]{1,2})\)',t) if m in LET}
npages=lambda: int(subprocess.run(['pdfinfo',f'{D}/body.pdf'],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0])
nm=set(); run(nm); g=[x for x in gaps() if x[0]<npages()]
print('start',g)
for it in range(4):
    cand=set()
    for p,_,_ in g: cand|=hag_on(p)
    cand-=nm
    if not cand: break
    nm|=cand; run(nm); g2=[x for x in gaps() if x[0]<npages()]
    print('try',sorted(nm),g2)
    g=g2
json.dump(sorted(nm),open(f'{D}/hg_newmode.json','w'))
print('final',sorted(nm),g)
