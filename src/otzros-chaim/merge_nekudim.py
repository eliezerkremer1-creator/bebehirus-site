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
for k in [x for x in ['nekudim','brudim','atik','arich','aba','zeir','rapach','anach','leida','muchin','tzelem','iburim','melachim','partzufim','nukva','yaakov','rachel','hearot','onaah'] if __import__('os').path.exists(x+'/inyan.txt')]:
    t=open(k+'/inyan.txt',encoding='utf8').read()
    ps=[p for p in re.split(r'\n\s*\n',t) if p.strip()]
    o=[p.strip() if p.lstrip().startswith('@@') else ' '.join(p.split()) for p in ps]
    open(k+'/open.txt','w',encoding='utf8').write('\n\n'.join(o)+'\n')

# ההקדמות: שני הכרכים מאותו קובץ (inyan); במהדורה הפשוטה כל ענין הוא פסקה
import os
if os.path.exists('hakdama/inyan-1.txt'):
    open('hakdama/inyan.txt','w',encoding='utf8').write('\n\n\n'.join(open(f'hakdama/inyan-{i}.txt',encoding='utf8').read().strip('\n') for i in '123')+'\n')
    for k in ['hakdama','od-hakdama']:
        t=open(k+'/inyan.txt',encoding='utf8').read().strip()
        ps=[]
        for sec in re.split(r'\n[ \t]*\n[ \t]*\n+',t):
            for l in ['\x00']+[x for x in sec.split('\n') if x.strip()]:   # a heading or a lettered item starts its own paragraph
                if l=='\x00' or l.startswith('@@') or (ps and ps[-1].startswith('@@H@@')): ps.append('' if l=='\x00' else l.strip())
                else: ps[-1]=(ps[-1]+' '+l.strip()).strip()
        open(k+'/open.txt','w',encoding='utf8').write('\n\n'.join(p for p in ps if p)+'\n')
