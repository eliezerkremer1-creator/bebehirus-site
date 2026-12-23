"""remasweep.py rif.txt ... -> list SA seifim cited in ^^ refs that contain a Rema (הגה) or
'יש אומרים' not already quoted in a % hagaha of that file. Output for human/agent review."""
import re, sys
S = '/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
FILES = {'או"ח': 'sa_oc.txt', 'יו"ד': 'sa_yd.txt', 'אה"ע': 'sa_אבן העזר.txt', 'אבה"ע': 'sa_אבן העזר.txt',
         'חו"מ': 'sa_חושן משפט.txt'}
cache = {}
def load(fn):
    if fn in cache: return cache[fn]
    t = open(S + fn, encoding='utf-8').read()
    sim = re.split(r'<h2>(סימן [^<]*)</h2>', t); D = {}
    for i in range(1, len(sim), 2):
        body = re.sub(r'<[^>]+>', '', sim[i + 1])
        segs = re.split(r'(?:^|\n)\((\S{1,3})\) ', body)
        D[sim[i].split()[1]] = {segs[j]: segs[j + 1].strip() for j in range(1, len(segs) - 1, 2)}
    cache[fn] = D; return D
def key(h): return h.replace('"', '').replace("'", '').replace('״', '').replace('׳', '')
def norm(s): return re.sub(r'[^א-ת]', '', re.sub(r'\([^)]*\)', '', s))
HEB = 'אבגדהוזחטיכלמנסעפצקרשת'
VAL = dict(zip(HEB, [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
def num(h): return sum(VAL.get(c, 0) for c in key(h))
def heb(n):
    out = ''
    for v, c in sorted(((v, c) for c, v in VAL.items()), reverse=True):
        while n >= v:
            if n in (15, 16): return out + ('טו' if n == 15 else 'טז')
            out += c; n -= v
    return out
for f in sys.argv[1:]:
    txt = open(f, encoding='utf-8').read()
    hag = norm(' '.join(l for l in txt.split('\n') if l.startswith('%')))
    seen = set()
    for ln, line in enumerate(txt.split('\n'), 1):
        for ref in re.findall(r'\^\^([^\x00<]*)', line):
            for part in ref.split('·'):
                part = part.strip()
                m = re.match(r'(?:שו"ע|רמ"א|שו"ע ורמ"א)\s+(או"ח|יו"ד|אה"ע|אבה"ע|חו"מ)?\s*(?:סימן\s+)?(\S+)\s+(?:סעיף\s+)?(\S+?)(?:[-–](\S+))?$', part)
                if not m: continue
                fn = FILES.get(m.group(1) or 'או"ח'); D = load(fn)
                sim = key(m.group(2)); a = num(m.group(3)); b = num(m.group(4)) if m.group(4) else a
                for s in range(a, b + 1):
                    sk = heb(s); body = D.get(sim, {}).get(sk)
                    if not body or (fn, sim, sk) in seen: continue
                    seen.add((fn, sim, sk))
                    flags = []
                    if 'הגה' in body:
                        rema = body.split('הגה', 1)[1]
                        if norm(rema)[:40] not in hag: flags.append('REMA')
                    if re.search(r'וי"א|ויש אומרים|ויש מי שאומר|ויש חולקין|ויש מחמירין|ויש מקילין', body.split('הגה')[0]):
                        flags.append('YESH-OMRIM')
                    if flags:
                        print(f'{f}\tline {ln}\t{fn} {sim}:{sk}\t{",".join(flags)}\t{body[:600]}')
