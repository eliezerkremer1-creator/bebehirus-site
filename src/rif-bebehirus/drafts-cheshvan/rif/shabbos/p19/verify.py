import re, sys, difflib
# usage: verify.py rifN.txt raw.txt startpat endpat rashi_file
S = '/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
mine_f, raw_f, a, b = sys.argv[1:5]

def words(t):
    t = t.replace('**', '')
    t = re.sub(r'[׳״]', '', t)
    t = t.replace('־', ' ')
    t = re.sub(r'[^א-ת"\' ]', ' ', t)
    t = t.replace("'", "").replace('"', '')
    return t.split()

mine = open(mine_f, encoding='utf-8').read().split('\n')
out = []
for ln in mine:
    if ln.startswith('@') or ln.startswith('%') or not ln.strip():
        continue
    if ln.startswith('#'):
        if ln.startswith('#הדרן') or ln in ('#משנה:', '#גמרא:'):
            continue
    ln = re.sub(r'<<.+?\|.+?>>', '', ln)
    ln = re.sub(r'\^\^.*$', '', ln)
    ln = re.sub(r'\[\[[^|\]]+\|(.+?)\]\]', r'\1', ln)
    ln = re.sub(r'\{.+?\}', '', ln)
    ln = re.sub(r'\([^)]*\)', '', ln)
    out.append(ln)
mw = words(' '.join(out))

raw = open(raw_f, encoding='utf-8').read()
i = raw.index(a); j = raw.index(b, i) + len(b)
raw = raw[i:j]
raw = re.sub(r'<b>סליקו[^<]*</b>', '', raw)
raw = re.sub(r'<b><big>(?:גמ\'|מתני\'?|מתני)</big></b>', '', raw)
raw = re.sub(r'<h2>[^<]*</h2>', '', raw)
raw = re.sub(r'<[^>]+>', '', raw)
raw = re.sub(r'\([^)]*\)', '', raw)
rw = words(raw)
sm = difflib.SequenceMatcher(None, rw, mw, autojunk=False)
nd = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != 'equal':
        nd += 1
        print('DIFF', op, 'SRC:', ' '.join(rw[max(0,i1-3):i2+3]), '|| MINE:', ' '.join(mw[max(0,j1-3):j2+3]))
print('word diffs:', nd, 'src words', len(rw), 'mine', len(mw))

# rashi check
R = open(S + '/rashi_shabbos.txt', encoding='utf-8').read().replace("''", '"')
Rp = re.sub(r'<[^>]+>', '', R)
txt = open(mine_f, encoding='utf-8').read()
bad = 0
for dh, body in re.findall(r'<<(.+?)\|(.+?)>>', txt):
    if (dh + '. ' + body) not in Rp and (dh + '.' + body) not in Rp:
        if body not in Rp or dh not in Rp:
            bad += 1; print('RASHI NOT VERBATIM:', dh, '|', body[:60])
        else:
            print('RASHI dh/body found separately (check pairing):', dh)
print('rashi notes:', len(re.findall(r'<<', txt)), 'bad', bad)
# hagaha check
SRCS = {'sa': re.sub(r'<[^>]+>', '', open(S + '/sa_oc.txt', encoding='utf-8').read())}
sys.path.insert(0, S)
from strip import strip
SRCS['rmb'] = strip(open(S + '/rmb_שבת.txt', encoding='utf-8').read())
SRCS['yd'] = re.sub(r'<[^>]+>', '', open(S + '/sa_yd.txt', encoding='utf-8').read())
SRCS['rmbm'] = strip(open(S + '/rmb_מילה.txt', encoding='utf-8').read())
SRCS['tur'] = re.sub(r'<[^>]+>', '', open(S + '/tur_oc.txt', encoding='utf-8').read())
for ln in txt.split('\n'):
    if ln.startswith('%'):
        lash = ln[1:].split('|')[0]
        segs = [s for s in re.split(r' ?\.\.\. ?', lash) if s]
        ok = all(any(s in v for v in SRCS.values()) for s in segs)
        print('HAGAHA', 'OK' if ok else 'NOT VERBATIM', lash[:50])
