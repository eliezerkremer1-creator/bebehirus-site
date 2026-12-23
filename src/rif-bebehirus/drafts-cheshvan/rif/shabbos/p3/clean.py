import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
L=open(S+'/rifall/ריף שבת.txt',encoding='utf-8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
out=[]
for ln in L[a-1:b]:
    ln=re.sub(r'<i data-commentator[^>]*></i>','',ln)
    ln=re.sub(r'<sup[^>]*>.*?</sup>','',ln)
    m=re.match(r'<h2>דף (.*)</h2>',ln)
    if m: out.append('@'+m.group(1)); continue
    ln=re.sub(r'\(דף ([^)]*)\)',r'{דף \1}',ln)
    ln=ln.replace("<b><big>מתני'</big></b>","#משנה:\n").replace("<b><big>גמ'</big></b>","#גמרא:\n")
    ln=re.sub(r'<b><big>(.*?)</big></b>',r'\1',ln)
    ln=re.sub(r'\s+',' ',ln).strip()
    out.append(ln)
print('\n'.join(out))
