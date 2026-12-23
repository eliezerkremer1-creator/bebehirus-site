# שחזור טקסט (כולל ניקוד) מתוך ה-PDF הסופי של הקונטרס: שורה אחר שורה
import fitz,unicodedata,sys,re
def mark(ch): return unicodedata.combining(ch) or ch in '\u05bc\u05c1\u05c2\u05bf'
def has_nikud(chars): return any('\u05b0'<=c['c']<='\u05c7' and c['c'] not in '\u05be\u05c0\u05c3\u05c6' for c in chars)
def voc_line(chars):
  out=[]; pending=[]; prev_base=None
  for c in chars:
    ch=c['c']
    if ch==' ':
      w=c['bbox'][2]-c['bbox'][0]; sz=c['_sz']
      if prev_base is not None and (prev_base['bbox'][0]-c['bbox'][2] > 0.005 or abs(w-0.20492*sz)<0.012): out.append(' ')
      continue
    if mark(ch): pending.append(ch); continue
    out.append(ch+''.join(pending)); pending=[]; prev_base=c
  if pending and out: out[-1]+=''.join(pending)
  return unicodedata.normalize('NFC',''.join(out))
def plain_line(chars):
  cs=sorted(chars,key=lambda c:-(c['bbox'][0]+c['bbox'][2])/2)
  s=''.join(c['c'] for c in cs)
  s=re.sub(r'[0-9A-Za-z.,:\-–]*[0-9A-Za-z]+[0-9A-Za-z]*', lambda m:m.group(0)[::-1], s)
  return s
def page_lines(p):
  raw=p.get_text('rawdict'); res=[]
  for b in raw['blocks']:
    for l in b.get('lines',[]):
      chars=[dict(c,_sz=s['size'],_f=s['font']) for s in l['spans'] for c in s['chars']]
      if not chars: continue
      s=voc_line(chars) if has_nikud(chars) else plain_line(chars)
      fonts=[sp['font'] for sp in l['spans'] if ''.join(c['c'] for c in sp['chars']).strip()]
      res.append((l['bbox'],s,max(sp['size'] for sp in l['spans']), fonts[0] if fonts else l['spans'][0]['font'], [ (sp['font'],sp['size'],sp['color']) for sp in l['spans']]))
  # merge fragments of the same visual line (same y, same size), right to left
  res.sort(key=lambda r:(round(r[0][1]),-r[0][0]))
  out=[]
  for r in res:
    if out and abs(out[-1][0][1]-r[0][1])<1 and abs(out[-1][2]-r[2])<0.2 and r[0][2] <= out[-1][0][0]+2:
      pb=out[-1]; bb=(min(pb[0][0],r[0][0]),pb[0][1],max(pb[0][2],r[0][2]),pb[0][3])
      out[-1]=(bb,pb[1]+' '+r[1],pb[2],pb[3],pb[4]+r[4])
    else: out.append(r)
  return out
if __name__=='__main__':
  d=fitz.open('old18.pdf')
  for bb,s,sz,f,sp in page_lines(d[int(sys.argv[1])]): print(round(bb[1]),round(sz,1),f[:20],'|',s)
