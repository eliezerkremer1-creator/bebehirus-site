"""combine.py OUT.pdf MASECHET_NAME perekdir1 perekdir2 ...
Builds one book: front cover (masechta, no perek) + dedication + all perek bodies
(each perek's body.pdf, renumbered continuously) + padding + back cover."""
import sys, os, io, subprocess
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
out, mas, dirs = sys.argv[1], sys.argv[2], sys.argv[3:]
R = "/home/claude/rif"
work = os.path.join(os.path.dirname(os.path.abspath(out)), "_book")
os.makedirs(work, exist_ok=True)
env = dict(os.environ, RIF_MAS=mas, RIF_PRK=os.environ.get("RIF_PRK", "השלם"))
subprocess.run(["python3", f"{R}/covers.py"], cwd=work, env=env, check=True)

def stamp(n, w, h):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(w, h))
    c.setFillColorRGB(1, 1, 1); c.rect(w/2 - 45, 18, 90, 20, stroke=0, fill=1)
    c.setFillColorRGB(0, 0, 0); c.setFont("DV", 10); c.drawCentredString(w/2, 25.06, str(n))
    c.save(); b.seek(0); return PdfReader(b).pages[0]

W = PdfWriter()
W.append(PdfReader(f"{work}/cover_front.pdf"))
W.append(PdfReader(os.environ.get("RIF_DED", f"{R}/dedication.pdf")))
n = int(os.environ.get("START", "1")) - 1
for d in dirs:
    for p in PdfReader(os.path.join(d, "body.pdf")).pages:
        n += 1
        p.merge_page(stamp(n, float(p.mediabox.width), float(p.mediabox.height)))
        W.add_page(p)
while (len(W.pages) + 1) % 4:
    W.add_blank_page()
W.append(PdfReader(f"{work}/cover_back.pdf"))
W.write(out)
print(out, len(W.pages), "pages,", n, "body pages")
