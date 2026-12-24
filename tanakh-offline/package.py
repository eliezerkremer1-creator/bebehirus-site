#!/usr/bin/env python3
"""Makes the zip to hand out: tanakh.html + licenses-and-font-sources/ (licences, original Culmus fonts, make_stam.py).
Usage: python3 package.py <tanakh.html> <culmus-dir> <out.zip> [mefarshim-dir]"""
import sys, zipfile, re
from pathlib import Path
html, culmus, out = map(Path, sys.argv[1:4]); here = Path(__file__).parent
mef = Path(sys.argv[4]) if len(sys.argv) > 4 else None      # the folder made by build_mef.py
fam = re.compile(r"^(FrankRuehlCLM|KeterYG|ShofarRegular|NachlieliCLM|SimpleCLM|StamAshkenazCLM|StamSefaradCLM)")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(html, "tanakh.html")
    if mef:
        for f in sorted(mef.iterdir()):
            if f.suffix in (".js", ".txt"): z.write(f, "mefarshim/" + f.name)
    for f in ["tanakh.ico", "tanakh-icon.png"]: z.write(here / "icon" / f, "icon/" + f)
    z.writestr("icon/README.txt", "tanakh.ico = the program icon for a desktop shortcut (Windows: right-click a shortcut to tanakh.html > Properties > Change Icon > Browse > tanakh.ico).\n")
    d = "licenses-and-font-sources/"
    for f in ["LICENSE-OSHB.md", "LICENSE-CULMUS.txt", "GNU-GPL.txt", "LICENSE-NOTO.txt", "make_stam.py", "make_simple.py", "fix_marks.py"]:
        z.write(here / "fonts" / f, d + f)
    for f in sorted(culmus.iterdir()):
        if fam.match(f.name) and f.suffix in (".ttf", ".otf"): z.write(f, d + "culmus-original-fonts/" + f.name)
    z.writestr(d + "README.txt", "Fonts in tanakh.html: Noto Serif Hebrew (SIL OFL 1.1) and Culmus fonts (GPL v2 with font exception).\n"
      "The two Stam fonts inside the program are modified versions of Culmus Stam Ashkenaz/Sefarad (nikud and taamim added from Keter YG).\n"
      "make_stam.py in this folder produces them from the original fonts in culmus-original-fonts/.\n"
      "The font Simple is Culmus Simple CLM with the cantillation marks (taamim) added from Keter YG; make_simple.py produces it.\n"
      "fix_marks.py moves wide taamim (etnachta...) aside when a vowel is under the same letter (applied to the Culmus and Noto fonts).\n")
print(out)
