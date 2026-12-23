import importlib.util, glob, os, random, sys, weasyprint
D = os.path.dirname(os.path.abspath(__file__)); F = '/home/claude/w/fonts/package/files'; LOGO = f'file://{D}/logo.png'
CSS = f"""
@font-face{{font-family:'FRL';src:url('file://{F}/frank-ruhl-libre-hebrew-400-normal.woff');font-weight:400}}
@font-face{{font-family:'FRL';src:url('file://{F}/frank-ruhl-libre-hebrew-700-normal.woff');font-weight:700}}
@page{{size:A4;margin:14mm 15mm 16mm 15mm;@bottom-center{{content:"מיזם ״ושננתם״ · תלמוד תורה דובר שלום – מיצד · עמוד " counter(page);font-family:'FRL';font-size:8.5pt;color:#888}}}}
body{{direction:rtl;font-family:'FRL',serif;font-size:12.5pt;line-height:1.45;color:#222}}
.hd{{text-align:center;margin-bottom:5mm}} .hd img{{width:22mm}}
.hd .t1{{font-size:10.5pt;color:#555}} .hd h1{{font-size:21pt;margin:1mm 0;color:#3a2f22}} .hd .t2{{font-size:10pt;color:#666}}
h2{{font-size:14pt;color:#5a4318;background:#f6efdf;border-right:4pt solid #a8873e;padding:1.5mm 3mm;margin:6mm 0 3mm;page-break-after:avoid}}
.src{{font-size:9.5pt;color:#777;font-weight:400}}
.q{{page-break-inside:avoid;margin:0 0 2.2mm}} .q b{{color:#222}} .a{{color:#2f6b2f;font-weight:700;margin-right:6mm}}
.fields{{display:flex;justify-content:space-between;border-bottom:1.5pt solid #333;padding-bottom:2mm;margin-bottom:3mm;font-size:11pt}}
table.o{{width:96%;margin-right:5mm;border-collapse:collapse}} table.o td{{width:50%;padding:.3mm 0;vertical-align:top}}
.br{{page-break-before:always}}
.key td{{padding:.5mm 2mm;border-bottom:.5pt solid #ddd;font-size:11pt}}
"""
def load(p):
    s = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.SECTIONS
def page(b): return f'<html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{b}</body></html>'
def head(title, sub):
    return f'<div class="hd"><img src="{LOGO}"><div class="t1">תַּלְמוּד תּוֹרָה דּוֹבֵר שָׁלוֹם · מֵיצַד · מִיזָם ״וְשִׁנַּנְתָּם״</div><h1>{title}</h1><div class="t2">{sub}</div></div>'
L = 'אבגד'
def build(name, files, out):
    secs = [s for f in files for s in load(f)]
    nr = sum(len(s['review']) for s in secs); nt = sum(len(s['test']) for s in secs)
    # review
    b = [head(f'שְׁאֵלוֹת חֲזָרָה – {name}', f'הַנּוֹשְׂאִים שֶׁהֻשְׁמְטוּ · {nr} שְׁאֵלוֹת · עִם תְּשׁוּבוֹת – לַמְּלַמֵּד')]
    for s in secs:
        b.append(f'<h2>{s["title"]} <span class="src">({s["src"]})</span></h2>')
        for i, (q, a) in enumerate(s['review'], 1):
            b.append(f'<div class="q"><b>{i}. {q}</b><div class="a">◄ {a}</div></div>')
    weasyprint.HTML(string=page(''.join(b))).write_pdf(f'{out}/שאלות חזרה - {name}.pdf')
    # test + key
    rnd = random.Random(5787); b = [head(f'מִבְחָן – {name}', f'הַנּוֹשְׂאִים שֶׁהֻשְׁמְטוּ · {nt} שְׁאֵלוֹת'),
         '<div class="fields"><span>שֵׁם הַתַּלְמִיד: ______________</span><span>כִּתָּה: ______</span><span>תַּאֲרִיךְ: __________</span><span>צִיּוּן: ______</span></div>',
         '<p><b>הוֹרָאוֹת:</b> קְרָא כָּל שְׁאֵלָה בְּעִיּוּן, וְהַקֵּף בְּעִגּוּל אֶת הָאוֹת שֶׁלְּיַד הַתְּשׁוּבָה הַנְּכוֹנָה. בְּהַצְלָחָה!</p>']
    key = []; n = 0
    for s in secs:
        if not s['test']: continue
        b.append(f'<h2>{s["title"]}</h2>'); kr = []
        for q, o in s['test']:
            n += 1; c = o[0]; o = o[:]; rnd.shuffle(o); k = o.index(c)
            cells = [f'<td><b>{L[j]}.</b> {x}</td>' for j, x in enumerate(o)]
            b.append(f'<div class="q"><b>{n}. {q}</b><table class="o"><tr>{cells[0]}{cells[1]}</tr><tr>{cells[2]}{cells[3]}</tr></table></div>')
            kr.append(f'<tr><td>{n}</td><td><b>{L[k]}</b></td><td>{c}</td></tr>')
        key.append(f'<h2>{s["title"]}</h2><table class="key">{"".join(kr)}</table>')
    weasyprint.HTML(string=page(''.join(b))).write_pdf(f'{out}/מבחן - {name}.pdf')
    weasyprint.HTML(string=page(head(f'תְּשׁוּבוֹת לַמִּבְחָן – {name}', 'הָאוֹת הַנְּכוֹנָה וְהַתְּשׁוּבָה') + ''.join(key))).write_pdf(f'{out}/תשובות למבחן - {name}.pdf')
    print(name, len(secs), nr, nt)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    build(sys.argv[2], sys.argv[3:], out)
