# בונה את sa.py (מקורות סעיפים א'–ז') מתוך ה-PDF הסופי, לפי הכותרות שב-da.py
import re
from blocks import get_blocks, letters
names=['A_AGUDA','A_BEDEK18','A_BEDEK21','A_G10','A_G17','A_G32','A_HAGSMK','A_KOLBO','A_MISHLEI','A_MORD588','A_MORD599','A_RAN2','A_RAN5','A_RASHI10','A_RASHI17','A_RIF','A_RMB14','A_RMB15','A_ROSH','A_SHEV','A_SHMUEL','A_TH1','A_TH2','A_TUR']
open('sa.py','w').write('\n'.join(f"{n}='@@{n}@@'" for n in names)+'\n')
import da
t2v={}
for s,items in da.BN.items():
  for (l,title,note,q) in items:
    if q and q.startswith('@@'): t2v.setdefault(q.strip('@'),title)
for k,(title,note,_,q) in da.GN.items():
  if q and q.startswith('@@'): t2v.setdefault(q.strip('@'),title)
B=get_blocks()
out=["# -*- coding: utf-8 -*-","# מקורות סעיפים א'–ז' – שוחזרו מהקונטרס הסופי (PDF)"]
for n in names:
  title=t2v.get(n)
  cands=[b for b in B if b['text'] and letters(title) in letters(b['title'])]
  cands.sort(key=lambda b: (len(letters(b['title']))-len(letters(title)), b['page']))
  if not cands: print('MISSING',n,title); out.append(f"{n} = ''"); continue
  out.append(f"{n} = {' '.join(cands[0]['text'])!r}")
open('sa.py','w').write('\n'.join(out)+'\n')
print('sa.py written')
