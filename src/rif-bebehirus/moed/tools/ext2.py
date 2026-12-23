import subprocess,re
import sys; F=sys.argv[1]; PFX=sys.argv[2]; NP=int(sys.argv[3])
P='\'".,;:()[]?!'
def fixtok(w):
    # leading punctuation belongs at end (visual-left), trailing opening brackets belong at start
    m=re.match(r'^([\'.,;:)\]?!]+)(.*)$',w)
    if m and m.group(2): w=m.group(2)+m.group(1)
    return w
def page(n):
    t=subprocess.run(["pdftotext","-raw","-f",str(n),"-l",str(n),F,"-"],capture_output=True,text=True).stdout
    t=re.sub('[\u202a-\u202e\u200e\u200f]','',t)
    return [' '.join(fixtok(x) for x in reversed(l.split(' '))) for l in t.split('\n')]
fs={k:open(PFX+k+'.txt','w') for k in('rif','kz','hag','rashi')}
for n in range(1,NP+1):
    L=page(n); sec='rif'; seen=set()
    for k in fs: fs[k].write(f'\n@@{n}\n')
    for i,l in enumerate(L):
        s=l.strip()
        nxt=L[i+1].strip() if i+1<len(L) else ''
        if '❖' in s: sec='kz';continue
        if sec!='rashi' and re.fullmatch(r'\([א-ת]{1,2}\)',s) and re.match(r'(מחלוקת|תוספת דין|המשך)',nxt): sec='hag'
        if re.fullmatch(r'\d+',s):
            if sec in('kz','hag') or s in seen: sec='rashi'
            seen.add(s)
        fs[sec].write(l+'\n')
