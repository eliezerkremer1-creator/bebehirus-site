import re, sys, html
from pasuk import lookup
from weasyprint import HTML

src, out = sys.argv[1], sys.argv[2]
TITLE_CENTER = "רי״ף  מאימתי  פרק ראשון  ברכות"

def inline(s):
    notes = []
    def keep(m):
        notes.append((m.group(1), m.group(2)))
        return "\x00%d\x00" % (len(notes) - 1)
    s = re.sub(r"<<(.+?)\|(.+?)>>", keep, s)
    s = html.escape(s, quote=False)
    def pas(m):
        ref, plain = m.group(1), m.group(2)
        v = lookup(ref, plain)
        if not v:
            print("PASUK NOT FOUND", ref, plain); v = plain
        return '<span class="mm">(' + ref + ')</span> <span class="pasuk">״' + v + '״' + m.group(3) + '</span>'
    s = re.sub(r"\[\[(.+?)\|(.+?)\]\]([;,.:!?]*)", pas, s)
    s = re.sub(r"\{(.+?)\}", r'<span class="mm">(\1)</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = s.replace('"', "”") if False else s
    def fnrun(m):
        ids = [int(x) for x in re.findall(r"\x00(\d+)\x00", m.group(0))]
        inner = " ".join('<b class="dh">' + html.escape(notes[i][0]) + '.</b> ' + html.escape(notes[i][1]) for i in ids)
        return '<span class="fn">' + inner + '</span>'
    s = re.sub(r"(?:\x00\d+\x00)+", fnrun, s)
    return s

lines = open(src, encoding="utf-8").read().split("\n")
body = []
pending = None
gap = False
first = True
for ln in lines:
    ln = ln.rstrip()
    if not ln:
        gap = True
        continue
    if ln.startswith("@"):
        pending = ln[1:].strip()
        continue
    cls = ["l"]
    if gap and not first:
        cls.append("gap")
    gap = False
    if ln.startswith("%"):
        txt, src_ = ln[1:].split("|", 1)
        body.append('<div class="hg"><span class="hgl">הגהה:</span> ' + html.escape(txt, quote=False) + ' <span class="hgs">(' + html.escape(src_, quote=False) + ')</span></div>')
        gap = False
        continue
    if ln.startswith("#"):
        cls = ["h"] + (["gap"] if not first else [])
        content = "<b>" + inline(ln[1:]) + "</b>"
    else:
        content = inline(ln)
    mark = ""
    if pending:
        mark = f'<span class="amud" data-d="דף {pending}">{pending}</span>'
        pending = None
    body.append(f'<p class="{" ".join(cls)}">{mark}{content}</p>')
    first = False

css = f"""
@page {{
  size: A4; margin: 24mm 20mm 20mm 20mm;
  @top-right {{ content: string(daf, start); width: 32mm; white-space: nowrap; text-align: right; font: 700 14pt 'Frank Ruhl Libre'; vertical-align: bottom; padding-bottom: 2mm; border-bottom: .8pt solid #000; }}
  @top-center {{ content: "{TITLE_CENTER}"; font: 700 15pt 'Frank Ruhl Libre'; vertical-align: bottom; padding-bottom: 2mm; border-bottom: .8pt solid #000; width: 106mm; }}
  @top-left {{ content: ""; width: 32mm; border-bottom: .8pt solid #000; }}
  @bottom-center {{ content: counter(page); font: 10pt 'Frank Ruhl Libre'; }}
  @footnote {{ border-top: .6pt solid #000; padding-top: 2mm; margin-top: 3mm; }}
}}
html {{ direction: rtl; }}
body {{ font-family: 'Frank Ruhl Libre'; font-size: 13.2pt; line-height: 1.5; }}
.cols {{ column-count: 2; column-gap: 11mm; column-fill: auto; }}
p {{ margin: 0; padding-right: 1.3em; text-indent: -1.3em; orphans: 1; widows: 1; }}
p.gap {{ margin-top: .75em; }}
p.h {{ font-size: 15pt; margin-bottom: .15em; break-after: avoid; }}
.pasuk {{ font-family: 'Taamey Ashkenaz'; font-size: 1.12em; }}
.nb {{ }}\n.mm {{ font-size: 9.5pt; white-space: nowrap; }}
.amud {{ string-set: daf attr(data-d); font-weight: 700; font-size: 10pt; border: .6pt solid #000; padding: 0 1mm; margin-left: 1.5mm; }}
p {{ position: relative; }}
.dh {{ font-family: 'Frank Ruhl Libre'; font-weight: 700; }}
.hg {{ font-family: 'Noto Rashi Hebrew'; font-size: 9.6pt; line-height: 1.45; text-align: justify; border: .6pt solid #555; padding: 1.5mm 2mm; margin: 1.5mm 0 2mm 0; background: #f4f4f4; break-inside: auto; }}
.hgl {{ font-family: 'Frank Ruhl Libre'; font-weight: 700; font-size: 10.5pt; }}
.hgs {{ font-family: 'Frank Ruhl Libre'; font-weight: 700; font-size: 9pt; }}
.fn {{ float: footnote; font-family: 'Noto Rashi Hebrew'; font-size: 9.5pt; line-height: 1.35; text-indent: 0; text-align: justify; }}
.fn::footnote-call {{ content: counter(footnote); font-size: 7.5pt; vertical-align: super; line-height: 0; }}
.fn::footnote-marker {{ content: counter(footnote) " "; font-weight: 700; }}
::footnote-call {{ }}


"""
doc = f"<html lang='he' dir='rtl'><head><meta charset='utf-8'><style>{css}</style></head><body><div class='cols'>{''.join(body)}</div></body></html>"
open(out.replace(".pdf", ".html"), "w", encoding="utf-8").write(doc)
HTML(string=doc).write_pdf(out)
print("done")
