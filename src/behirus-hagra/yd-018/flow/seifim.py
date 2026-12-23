# לשון השולחן ערוך (מחבר ורמ"א) של כל סעיף, מתוך קופסאות השולחן ערוך ב-PDF הסופי
import fitz,json,re,sys
sys.path.insert(0,'/home/claude/yd18')
from recon import page_lines
d=fitz.open('/home/claude/yd18/old18.pdf'); prev=None; lines=[]
for pn in range(1,len(d)):
  sa=[(round(sz,1),s) for bb,s,sz,f,sp in page_lines(d[pn]) if 60<bb[1]<330 and (14.55<sz<14.7 or 12.7<sz<12.9) and not (pn==1 and bb[1]<200)]
  key=' '.join(x[1] for x in sa)
  if key!=prev: lines+=sa
  prev=key
seifim=[]
LET=['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא','יב','יג','יד','טו','טז','יז','יח','יט','כ']
for sz,s in lines:
  k='m' if sz>14 else 'r'
  m=re.match(r'^\(([א-ת]{1,2})\)\s*(.*)$',s)
  if k=='m' and m and m.group(1) in LET and (len(seifim)==LET.index(m.group(1))):
    seifim.append([]); s=m.group(2)
  if seifim[-1] and seifim[-1][-1][0]==k: seifim[-1][-1]=(k,seifim[-1][-1][1]+' '+s)
  else: seifim[-1].append((k,s))
json.dump(seifim,open('/home/claude/yd18/flow/seifim.json','w'),ensure_ascii=False,indent=0)
print('seifim:',len(seifim))
