import subprocess,sys
for F in sys.argv[1:]:
    n=int([l for l in subprocess.run(['pdfinfo',F],capture_output=True,text=True).stdout.split('\n') if l.startswith('Pages')][0].split()[-1])
    r=[]
    for p in range(1,n+1):
        t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),F,'-'],capture_output=True,text=True).stdout
        lines=[l.strip('‫‬‏ ') for l in t.split('\n') if l.strip()][:12]
        r.append('Y' if 'שולחן ערוך' in lines else 'N')
    print(F.split('/')[-1], n, ''.join(r))
