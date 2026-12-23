#!/usr/bin/env python3
"""Group the three streams by amud (one amud = one printed page)."""
import json
d = json.load(open('/home/claude/build/streams.json', encoding='utf-8'))
G, R, S = d['G'], d['R'], d['S']
order = []
pages = {}
pending_pword = False
for i, t in enumerate(G):
    h = t['h']
    if 'class="amud"' in h:
        continue
    if 'class="ptitle"' in h:
        pending_pword = True
        continue
    a = t['amud']
    if a not in pages:
        pages[a] = {'amud': a, 'perek': t['perek'], 'g': [], 'r': [], 's': []}
        order.append(a)
    if pending_pword and h.startswith('<gb>'):
        h = '<span class="pword">%s</span>' % h[4:-5]
        pending_pword = False
    pages[a]['g'].append(h)
for t in R:
    pages[G[t['a']]['amud']]['r'].append(t['h'])
for t in S:
    pages[G[t['a']]['amud']]['s'].append(t['h'])
import re
HL='אבגדהוזחטיכלמנסעפצקרשת'
import os
TD='/home/claude/otz2/אוצריא/תנך/'
BOOKS={}
for sub in ('תורה','נביאים','כתובים'):
    for f in os.listdir(TD+sub):
        BOOKS[f[:-4]]=TD+sub+'/'+f
BOOKS['תהלים']=BOOKS['תהילים']
_cache={}
def pasuk(book, ch, v):
    if book not in BOOKS: return None
    if book not in _cache:
        d={}; cur=None
        for line in open(BOOKS[book],encoding='utf-8'):
            m=re.match(r'<h2>פרק (.+)</h2>',line.strip())
            if m: cur=m.group(1).strip(); continue
            m=re.match(r'\(([א-ת]+)\)\s*(.*)',line.strip())
            if m and cur:
                t=re.sub(r'<[^>]+>','',m.group(2))
                t=re.sub(r'[\u0591-\u05C7]','',t.replace('\u05be',' ')).replace('׃','').replace('|','')
                t=re.sub(r'\{[^}]*\}','',t)
                t=re.sub(r'\s+',' ',t).strip()
                d[(cur,m.group(1))]=t
        _cache[book]=d
    return _cache[book].get((ch,v))
for a in order:
    pg=pages[a]; refs=[]; g=pg['g']
    for i,h in enumerate(g):
        m=re.match(r'<ref>\((.*?)\)</ref>(.*)', h)
        if not m: continue
        ref=m.group(1).replace('\u00a0',' ')
        mm=re.match(r'(.+) ([א-ת]+), ([א-ת]+)$', ref)
        txt=pasuk(mm.group(1),mm.group(2),mm.group(3)) if mm else None
        if not txt:
            g[i]='<span class="paren">(%s)</span>' % ref + m.group(2)
            continue
        lab=HL[len(refs)%22]
        refs.append('<b>%s)</b> %s <span class="tref">[%s]</span>' % (lab, txt, ref))
        g[i]='<sup class="tom">%s</sup>' % lab + m.group(2)
    pg['torah']=refs
    pg['gilyon']=[]
# gilyon
cur=None
for line in open('/home/claude/data/gilyon.txt',encoding='utf-8'):
    line=line.strip()
    m=re.match(r'<h2>דף (.+)</h2>',line)
    if m: cur=m.group(1).strip(); continue
    if not line or line.startswith('<h') or cur not in pages: continue
    t=re.sub(r'<sup.*?</sup>|<i class="footnote">.*?</i>','',line)
    if re.match(r'<b>\s*תוס',t): continue
    pages[cur]['gilyon'].append(t)
out = [pages[a] for a in order]
json.dump(out, open('/home/claude/build/amudim.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out), out[0]['amud'], out[-1]['amud'])
print(sum(len(p['g']) for p in out) / len(out), sum(len(p['r']) for p in out) / len(out), sum(len(p['s']) for p in out) / len(out))
