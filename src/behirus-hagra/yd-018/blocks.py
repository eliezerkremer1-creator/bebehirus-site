# פירוק ה-PDF הסופי למקורות: כותרת, הערה, טקסט, עמודים
import fitz,re,unicodedata,json,os
from recon import page_lines
NIK=re.compile(r'[\u0591-\u05C7]')
def letters(s): return re.sub(r'[^א-ת]','',NIK.sub('',s))
def get_blocks(pdf='old18.pdf'):
  if os.path.exists('blocks.json'): return json.load(open('blocks.json'))
  d=fitz.open(pdf); blocks=[]; cur=None; last=None
  for pn,p in enumerate(d):
    for bb,s,sz,f,sp in page_lines(p):
      title_like = 11.2<sz<11.6 and ('LiberationSerif' in f or 'Type3' in f) and any(c==0x2f6b4f for _,_,c in sp)
      if title_like:
        if cur is not None and cur['page']==pn+1 and not cur['text'] and not cur['note'] and cur['title_y']==round(bb[1]):
          cur['title']+=' '+s; continue
        cur={'y':round(bb[1]),'title':s,'page':pn+1,'title_y':round(bb[1]),'note':[],'text':[],'pages':[pn+1]}; blocks.append(cur); last=cur; continue
      if 'המשך)' in s and 10.3<sz<10.7 and 'הדיבור' not in s:
        cur=last; continue
      if cur is None: continue
      if 'DavidLibre-Regular' in f and 12<sz<12.5:
        cur['text'].append(s)
        if pn+1 not in cur['pages']: cur['pages'].append(pn+1)
      elif 10.4<sz<10.8 and not cur['text'] and 'Bold' not in f and 'ביאור הגר' not in s and not s.startswith('באר הגולה'): cur['note'].append(s)
      elif sz>12.5 or ('Type3' in f and sz>10.8): cur=None
  json.dump(blocks,open('blocks.json','w'),ensure_ascii=False)
  return blocks
