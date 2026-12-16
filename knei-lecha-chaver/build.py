"""Builds knei-lecha-chaver.html: one self-contained file (fonts inlined). Usage: python3 build.py [out.html]"""
import base64, sys
from pathlib import Path
here = Path(__file__).parent
fonts = [("k-noto","noto-serif-hebrew"),("k-frank","frank-ruhl-libre"),("k-heebo","heebo"),("k-assistant","assistant")]
css = ""
for fam, stem in fonts:
    for w in (400, 700):
        b = base64.b64encode((here/"fonts"/f"{stem}-{w}.woff2").read_bytes()).decode()
        css += f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:U+0590-05FF,U+FB1D-FB4F,U+0020-007E,U+00A0,U+2000-206F}}\n'
html = (here/"template.html").read_text(encoding="utf8").replace("/*FONTS*/", css)
out = Path(sys.argv[1]) if len(sys.argv) > 1 else here/"knei-lecha-chaver.html"
out.write_text(html, encoding="utf8"); print(out, round(out.stat().st_size/1024), "KB")
