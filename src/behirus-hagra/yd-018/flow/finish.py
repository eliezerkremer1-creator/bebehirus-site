# כותרות רצות עם מספר הסעיף ומספר העמוד, ושער – ויוצא הקונטרס הגמור
import json, os, subprocess, sys, fitz, importlib.util
F='/home/claude/fonts/'
LET = ['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא','יב','יג','יד','טו','טז','יז','יח','יט','כ']
def heb(l): return l + "'" if len(l) == 1 else l[:-1] + '"' + l[-1]
w=json.load(open('where.json')); start={int(k[4:]):v for k,v in w.items() if k.startswith('seif')}
body=fitz.open('body.pdf'); N=body.page_count; heads=[]
for p in range(N):
    act=[s for s in range(20) if start[s]<=p and (s==19 or start[s+1]>p or start[s+1]==start[s]==p)]
    act=sorted(set(s for s in act if start[s]==p or s==max(x for x in range(20) if start[x]<=p)))
    heads.append(f"סעיף {heb(LET[act[0]])}" if len(act)==1 else f"סעיפים {heb(LET[act[0]])}–{heb(LET[act[-1]])}")
OFF=1
pages=''.join(f'''<div class="pg">{'' if p==0 else f'<div class="h"><span class="r">שולחן ערוך יורה דעה · סימן י"ח · {heads[p]}</span><span class="l">{p+1+OFF} · בהירות הגר"א</span></div>'}</div>''' for p in range(N))
css=f"""@font-face{{font-family:Frank;src:url('file://{F}FrankRuhlLibre.ttf');font-weight:300 900;unicode-range:U+0590-05FF}}
@font-face{{font-family:David;src:url('file://{F}DavidLibre-Regular.ttf')}}
@page{{size:A4;margin:0}} body{{margin:0;direction:rtl;font-family:Frank,David}}
.pg{{width:210mm;height:297mm;position:relative;break-after:page}}
.h{{position:absolute;top:9mm;right:14mm;left:14mm;display:flex;justify-content:space-between;font-size:9pt;color:#8a6d4a;border-bottom:.6pt solid #d8c09a;padding-bottom:2px}}"""
open('heads.html','w').write(f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{pages}</body></html>')
code=f'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto("file://{os.path.abspath('heads.html')}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
    pg.pdf(path="heads.pdf", format="A4", print_background=False, prefer_css_page_size=True); b.close()'''
subprocess.run(['python3','-c',code],check=True)
H=fitz.open('heads.pdf')
for p in range(N): body[p].show_pdf_page(body[p].rect, H, p)
spec=importlib.util.spec_from_file_location('cover','/home/claude/yd18/cover.py'); cv=importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
cv.F='file:///home/claude/fonts/'
cv.cover('יורה דעה', 'י"ח', 'דין בדיקת הסכין ופגימותיו. ובו כ\' סעיפים', 'cover.pdf')
out=fitz.open(); out.insert_pdf(fitz.open('cover.pdf')); out.insert_pdf(body)
out.save('/home/claude/yd18/yd18_flow.pdf', garbage=3, deflate=True)
print('done', out.page_count)
