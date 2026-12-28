# -*- coding: utf-8 -*-
# Builds the PDF and tightens any mishnah whose last page holds only a few lines.
# Usage: python3 fit_pdf.py <fonts-dir> <out.pdf>
import subprocess, sys, json, re, os
F, OUT = sys.argv[1], sys.argv[2]
tight = {}
if os.path.exists('tight.json'): os.remove('tight.json')
for rnd in range(3):
    json.dump(tight, open('tight.json', 'w'), ensure_ascii=False)
    subprocess.run([sys.executable, 'make_pdf.py', F], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--print-to-pdf=' + OUT, 'file://' + os.path.abspath('print.html')], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', OUT], capture_output=True, text=True).stdout).group(1))
    cur, changed = None, False
    for i in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), OUT, '-'], capture_output=True, text=True).stdout
        m = re.search(r'משנה (יא|[א-י])(?![א-ת])', t[:40]) if 'מסכת מגילה' in t[:200] else None
        if m: cur = 'משנה ' + m.group(1)
        elif cur and len(t) < 1500 and tight.get(cur, 0) < 2:
            tight[cur] = tight.get(cur, 0) + 1; changed = True
    print('round', rnd, 'pages', n, tight)
    if not changed: break
