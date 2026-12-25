# joins the three typed/opened parts of שער הנקודים into the files the builds read
import re
d='nekudim/'
def cat(names,out,sep='\n\n\n'):
    open(out,'w',encoding='utf8').write(sep.join(open(d+n,encoding='utf8').read().strip('\n') for n in names)+'\n')
cat([f'text-{i}.txt' for i in '123'],d+'text.txt','\n\n')
cat([f'eifa-print-{i}.txt' for i in '123'],d+'eifa-print.txt','\n\n')
cat([f'inyan-{i}.txt' for i in '123'],d+'inyan.txt')
cat([f'eifa-open-{i}.txt' for i in '123'],'eifa/nekudim.txt','\n\n')
cat([f'marks-{i}.txt' for i in '123'],d+'marks.txt','\n')
# open.txt for the plain edition: each stage of inyan becomes a paragraph
for k in [x for x in ['nekudim','brudim','atik','arich','aba','zeir','rapach','anach','leida'] if __import__('os').path.exists(x+'/inyan.txt')]:
    t=open(k+'/inyan.txt',encoding='utf8').read()
    ps=[p for p in re.split(r'\n\s*\n',t) if p.strip()]
    o=[p.strip() if p.lstrip().startswith('@@') else ' '.join(p.split()) for p in ps]
    open(k+'/open.txt','w',encoding='utf8').write('\n\n'.join(o)+'\n')
