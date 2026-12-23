#!/usr/bin/env python3
# extract Rif (large type) block from each PDF page's OCR text layer -> work_rr/ocr/<page>.txt and all.txt
import subprocess, re, os
P = '/mnt/user-data/attachments/ca32e932-7689-5742-a9d3-0581d001dc3a/28f757dd-Hebrewbooks_org_16102.pdf'
O = os.path.dirname(os.path.abspath(__file__)) + '/ocr'
os.makedirs(O, exist_ok=True)
allf = open(O + '/all.txt', 'w')
for p in range(33, 199):
    t = subprocess.check_output(['pdftotext', '-f', str(p), '-l', str(p), P, '-'], text=True)
    t = t.replace('‫', '').replace('‬', '').replace('‪', '')
    L = [l.strip() for l in t.split('\n')]
    out = []; started = False
    for l in L:
        if not started:
            if re.search(r'אלפ|צ ח|יצח|אלס|לפסי', l): started = True
            continue
        if re.search(r'יהונ|מלוניל|ברכת מש|ב ר כ ת', l): break
        if l: out.append(l)
    open(O + '/%d.txt' % p, 'w').write('\n'.join(out))
    allf.write('<<P%d>>\n' % p + '\n'.join(out) + '\n')
