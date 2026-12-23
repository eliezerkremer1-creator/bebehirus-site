import re, sys, os
sys.path.insert(0, '/home/claude/rif/beitza/tools')
from rs import load
from lib import sa, rm
# usage: MAS=ביצה expand.py src.txt out.txt
# <<=ד.#22>>  <<DH|=ד.#22>>  <<=נדה/סא:#3>>  ;  %=sa:oc:תצח:יח|mareh  %=rm:שביתת יום טוב:א,יט|mareh
MAS = os.environ['MAS']
_D = {}
def R(mas):
    if mas not in _D: _D[mas] = load(mas)
    return _D[mas]
err = 0
def rash(m):
    global err
    dh, ref = m.group(1), m.group(2)
    mas = MAS
    if '/' in ref: mas, ref = ref.split('/')
    daf, i = ref.split('#')
    try:
        rdh, tx = R(mas)[daf][int(i)]
    except Exception as e:
        print('BAD RASHI REF', ref, mas); err += 1; return m.group(0)
    if not dh:
        rdh = re.sub(r"^(מתני'|גמ'|גמרא|מתניתין)\s+", "", rdh).strip()
        dh = rdh
    tx = tx.strip()
    return '<<' + dh + '|' + tx + '>>'
def hag(m):
    global err
    kind, rest, mm = m.group(1), m.group(2), m.group(3)
    if kind == 'sa':
        ch, s, se = rest.split(':')
        t = sa(ch).get((s, se))
    else:
        f, ref = rest.rsplit(':', 1)
        c, h = ref.split(',')
        t = rm(f.replace('הלכות ', '')).get((c, h))
    if not t:
        print('BAD HAG REF', rest); err += 1; return m.group(0)
    t = re.sub(r'^[^:]*?ובו (?:\S+ )?סעיפים?(?: אחד)?:\s*', '', t.strip())
    return '%' + re.sub(r'\s+', ' ', t).strip() + '|' + mm
src = open(sys.argv[1], encoding='utf-8').read()
src = re.sub(r'<<([^|<>]*?)\|?=([^<>]+?)>>', rash, src)
src = re.sub(r'^%=(sa|rm):([^|]+)\|(.*)$', hag, src, flags=re.M)
open(sys.argv[2], 'w', encoding='utf-8').write(src)
print('expanded; errors:', err)
