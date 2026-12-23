# rend.py page [part]  -> renders Rif region crop to /home/claude/rif/shabbos/p3/print/img/rP_k.png (split into halves if tall)
import re,sys,subprocess,os
from collections import Counter
P='/mnt/user-data/attachments/ca32e932-7689-5742-a9d3-0581d001dc3a/65b8af4b-Hebrewbooks_org_46683.pdf'
t=open('/home/claude/rif/shabbos/p3/print/ball.html').read()
pages=re.split(r'<page ',t)[1:]
os.makedirs('/home/claude/rif/shabbos/p3/print/img',exist_ok=True)
for pn in map(int,sys.argv[1:]):
  p=pages[pn-74]
  ws=[(float(a),float(b),float(c),float(d)) for a,b,c,d in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">',p)]
  c=Counter(round(w[3]-w[1]) for w in ws)
  cand=[h for h in (12,10,9) if c.get(h,0)>40]; H=cand[0] if cand else 12
  if pn==87: H=9
  sel=[w for w in ws if round(w[3]-w[1])==H or (round(w[3]-w[1])>=13 and w[1]>50)]
  x0=max(0,min(w[0] for w in sel)-4); x1=min(443,max(w[2] for w in sel)+4)
  y0=max(0,min(w[1] for w in sel)-4); y1=min(634,max(w[3] for w in sel)+4)
  R=200; s=R/72
  n=2 if (y1-y0)>300 else 1
  step=(y1-y0)/n
  for k in range(n):
    ya=y0+k*step-(8 if k else 0); 
    out=f'/home/claude/rif/shabbos/p3/print/img/r{pn}_{k}'
    subprocess.run(['pdftoppm','-f',str(pn),'-l',str(pn),'-r',str(R),'-x',str(int(x0*s)),'-y',str(int(ya*s)),'-W',str(int((x1-x0)*s)),'-H',str(int((step+8)*s)),'-png','-singlefile',P,out])
    print(out+'.png')
