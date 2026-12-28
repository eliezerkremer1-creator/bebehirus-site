#!/usr/bin/env python3
"""Build the Shemot page from src.txt.
src format, one item per line:
  @<id>|<letter>|<aliyah or empty>
  B:<pasuk words with taamim>        bold words
  E:<gloss>                           explanation, notes inline as [[...]]
  P:<punctuation>                     text right after previous item
  N:<note only, attached to previous bold>
  T:<onkelos>
Inside notes, a hosafa in the different font is written {{...}}.
"""
import re, html, sys
src = open(sys.argv[1]).read().split('\n')
head = open('head.html').read()
tail = open('tail.html').read()
out = []
TWO_FONTS = False  # set True to show added explanation (‹…› in src) in the second font
if not TWO_FONTS: head = re.sub(r'<div class="legend">.*?</div>', '', head)
n = 0
cur = None
ch = 1
chaps = [('c1', 'פרק א')]
def flush():
    if not cur: return
    pid, let, ali, items, tg, notes = cur
    o = f'<section class="ps" id="c{ch}-{pid}" data-pid="c{ch}-{pid}">'
    if ali: o += f'<div class="aliyah">{ali}</div>'
    o += f'<div class="bi"><span class="pn">{let}</span>' + ''.join(items) + ' </div>'
    o += f'<div class="tg">{tg}</div>'
    if notes:
        o += '<ol class="notes">' + ''.join(notes) + '</ol>'
    o += '</section>'
    out.append(o)
def note(txt):
    global n
    n += 1
    txt = re.sub(r'\{\{(.*?)\}\}', r'<span class="hs">\1</span>', txt)
    cur[5].append(f'<li id="c{ch}-n{n}"><b>{n}</b> {txt}</li>')
    return f'<sup><a href="#c{ch}-n{n}" class="fr">{n}</a></sup>'
for line in src:
    if not line.strip(): continue
    if line.startswith('#C|'):
        flush(); cur = None
        _, num, title = line.split('|')
        ch = int(num); n = 0
        chaps.append((f'c{ch}', title))
        out.append(f'<h2 class="ch" id="c{ch}">{title}</h2>')
        continue
    if line.startswith('H:'):
        flush(); cur = None
        out.append(f'<p class="hk">{line[2:]}</p>')
        continue
    if line.startswith('@'):
        flush()
        pid, let, ali = line[1:].split('|')
        cur = [pid, let, ali, [], '', []]
        continue
    k, v = line[:2], line[2:]
    if k == 'B:':
        cur[3].append((' ' if cur[3] else '') + f'<b>{v}</b>')
    elif k == 'E:':
        bare = not re.sub(r'\[\[(.*?)\]\]', '', v).replace('‹', '').replace('›', '').strip()
        v = re.sub(r'\[\[(.*?)\]\]', lambda m: note(m.group(1)), v)
        v = re.sub(r'‹(.*?)›', r'<span class="tb">\1</span>' if TWO_FONTS else r'\1', v)
        cur[3].append(v if bare else f' <span class="ex">– {v}</span>')
    elif k == 'P:':
        cur[3].append(v)
    elif k == 'N:':
        cur[3].append(note(v))
    elif k == 'T:':
        cur[4] = v
flush()
alis = re.findall(r'id="(c\d+-\d+)" data-pid="[^"]*"><div class="aliyah">([^<]*)</div>', '\n'.join(out))
links = ''.join(f'<a class="al" href="#{i}">{a}</a>' for i, a in alis)
chl = ''.join(f'<a href="#{i}">{t}</a>' for i, t in chaps[1:])
head = head.replace('</nav>', chl + links + '</nav>', 1)
open(sys.argv[2], 'w').write(head + '\n'.join(out) + tail)
print('notes', n)
