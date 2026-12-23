import glob,re,os
def fix(t,ber,is_o):
    # mishna in ber5
    t=re.sub(r'(דברכת המזון)(\s+)מתני׳(\s+)(המתפלל וטעה)', r'\1\2{LBL:משנה}\3\4' if not is_o else r'\1\n\n{LBL:משנה}\n\4', t)
    pat=r'(?<![^\s:])גמ׳(?=\s)'
    out=[];last=0
    for m in re.finditer(pat,t):
        before=re.sub(r'(\{G:[^}]*\}|\s)+$','',t[:m.start()])
        if not (ber or before.endswith(':')): continue
        out.append(t[last:m.start()])
        out.append('\n{LBL:גמרא}\n' if is_o else '{LBL:גמרא}')
        last=m.end()
    out.append(t[last:]); t=''.join(out)
    if is_o: t=re.sub(r'[ \t]*\n[ \t]*\{LBL:','\n{LBL:',t); t=re.sub(r'(\{LBL:[^}]*\})[ \t]+','\\1',t); t=re.sub(r'\n{3,}','\n\n',t)
    return t
n=0
for f in glob.glob('*/clean.txt')+glob.glob('*/chunks/c*.txt')+glob.glob('*/chunks/o*.txt'):
    bk=f.split('/')[0]; t=open(f).read()
    nt=fix(t,bk.startswith('ber'),'/o' in f)
    if nt!=t: open(f,'w').write(nt); n+=1
print('changed',n)
