import sys, glob, subprocess, os
from PIL import Image
pdf, out = sys.argv[1], sys.argv[2]
for f in glob.glob('פלט/pv-*.png'): os.remove(f)
subprocess.run(['pdftoppm', '-r', '45', '-png', pdf, 'פלט/pv'], check=True)
fs = sorted(glob.glob('פלט/pv-*.png'))
a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(fs))
ims = [Image.open(f) for f in fs[a:b]]
w = sum(i.width for i in ims); h = max(i.height for i in ims)
o = Image.new('RGB', (w, h), 'white'); x = 0
for i in reversed(ims): o.paste(i, (x, 0)); x += i.width
o.save(out); print(len(fs))
