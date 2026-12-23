import re,sys,json
from collections import Counter
t=open('/home/claude/rif/shabbos/p3/print/ball.html').read()
pages=re.split(r'<page ',t)[1:]
out={}
for i,p in enumerate(pages):
  pn=74+i
  ws=[(float(a),float(b),float(c),float(d),w) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',p)]
  c=Counter(round(w[3]-w[1]) for w in ws)
  cand=[h for h in (12,10,9) if c.get(h,0)>40]
  H=cand[0] if cand else 12
  if pn in (87,): H=9
  sel=[w for w in ws if (round(w[3]-w[1])==H or (round(w[3]-w[1])>=13 and w[1]>50))]
  sel.sort(key=lambda w:(w[1]))
  lines=[];cur=[];y0=None
  for w in sel:
    if y0 is None or abs(w[1]-y0)>4:
      if cur: lines.append(cur)
      cur=[w]; y0=w[1]
    else: cur.append(w)
  if cur: lines.append(cur)
  L=[]
  for ln in lines:
    ln.sort(key=lambda w:-w[2])
    L.append(' '.join(w[4][::-1].replace('&quot;','"') for w in ln))
  out[pn]=L
json.dump(out,open('/home/claude/rif/shabbos/p3/print/ocr.json','w'),ensure_ascii=False,indent=0)
