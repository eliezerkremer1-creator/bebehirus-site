#!/usr/bin/env python3
# usage: rebuild.py N   -> rebuilds /home/claude/rif/shabbos/pN booklet with same title/cover strings
import re,sys,os,subprocess
n=sys.argv[1]; d='/home/claude/rif/shabbos/p%s'%n
html=open(d+'/body.html').read()
m=re.search(r'"(רי״ף[^"]*)"',html); title=m.group(1)
parts=[p.strip() for p in re.split(' +',title) if p.strip()]
if len(parts)!=4:
    # fallback split
    print('TITLE PARTS',parts)
name,prk=parts[1],parts[2]
env=dict(os.environ,RIF_TITLE=title,RIF_MAS='מסכת שבת',RIF_PRK='%s · %s'%(prk,name))
b2=d+'/build2.py' if os.path.exists(d+'/build2.py') else '/home/claude/rif/build2.py'
old=subprocess.run(['pdftotext','-raw',d+'/cover_front.pdf','-'],capture_output=True,text=True).stdout
print('title=%r prk=%r build=%s'%(title,env['RIF_PRK'],b2))
r=subprocess.run(['python3',b2,'rif%s.txt'%n,'body.pdf'],cwd=d,env=env,capture_output=True,text=True); print(r.stdout[-3000:],r.stderr[-3000:])
r=subprocess.run(['python3','/home/claude/rif/covers.py'],cwd=d,env=env,capture_output=True,text=True); print(r.stdout[-500:],r.stderr[-1500:])
new=subprocess.run(['pdftotext','-raw',d+'/cover_front.pdf','-'],capture_output=True,text=True).stdout
print('COVER SAME' if old==new else 'COVER DIFFERS:\n'+old+'\n---\n'+new)
r=subprocess.run(['/home/claude/rif/assemble.sh','.',d+'/rif_shabbos_perek%s.pdf'%n],cwd=d,capture_output=True,text=True); print(r.stdout,r.stderr[-1500:])
