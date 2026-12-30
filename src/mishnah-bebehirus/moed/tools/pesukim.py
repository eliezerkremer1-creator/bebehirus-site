# -*- coding: utf-8 -*-
# פסוקי הפרק: לכל משנה הפסוקים השייכים לה, בשלמותם, מנוסח המקרא שבאוצריא (ניקוד בלי טעמים).
# Usage: python3 pesukim.py <otzaria-repo>  -> writes pesukim.json  (read by build_guf.py)
import subprocess, sys, re, json, io
import os, importlib
SLUG = sys.argv[1]; REPO = '/home/claude/otz/otzaria-library'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'tools'))
D = importlib.import_module('data_' + SLUG); os.makedirs(os.path.join(ROOT, SLUG), exist_ok=True)
B0 = u'OraytaToOtzaria/ספרים/לא ממויין/מקרא/'
T = u'בראשית שמות ויקרא במדבר דברים'.split(); N = [u'יהושע', u'שופטים', u'שמואל א', u'שמואל ב', u'מלכים א', u'מלכים ב', u'ישעיה', u'ירמיה', u'יחזקאל', u'הושע', u'יואל', u'עמוס', u'עובדיה', u'יונה', u'מיכה', u'נחום', u'חבקוק', u'צפניה', u'חגי', u'זכריה', u'מלאכי']
K = [u'משלי', u'איוב', u'שיר השירים', u'רות', u'איכה', u'קהלת', u'אסתר', u'דניאל', u'עזרא', u'נחמיה', u'דברי הימים א', u'דברי הימים ב']
BOOK = dict([(b, u'תורה/' + b) for b in T] + [(b, u'נביאים/' + b) for b in N] + [(b, u'כתובים/' + b) for b in K] + [(u'תהלים', u'כתובים/תהילים')])
_c = {}
def book(b):
    if b not in _c:
        t = subprocess.run(['git', '-C', REPO, 'show', 'HEAD:' + B0 + BOOK[b] + '.txt'], capture_output=True).stdout.decode('utf8')
        d, pk = {}, None
        for ln in t.split('\n'):
            m = re.match(u'<h[23]>.*פרק-([א-ת]+)</h[23]>', ln)
            if m: pk = m.group(1); continue
            m = re.match(u'<h[34]>\\{([א-ת]+)\\}</h[34]>', ln)
            if m: ps = m.group(1); continue
            if pk and ln.strip() and not ln.startswith('<'): d[(pk, ps)] = ln.strip()
        _c[b] = d
    return _c[b]
def clean(v):
    # the pasuk as it is in the Tanach: nikud and te'amim, maqaf and sof pasuk (Eliezer asked for the te'amim)
    v = re.sub(r'\{[^}]*\}|\([^)]*\)', '', v)                  # parasha marks; the ketiv (in parentheses) is dropped
    v = v.replace('[', '').replace(']', '')                       # and the kri (in brackets) is kept
    v = re.sub(u'\u05d9[\u0591-\u05c7]*\u05d4[\u0591-\u05c7]*\u05d5[\u0591-\u05c7]*\u05d4[\u0591-\u05bd\u05bf-\u05c2\u05c4-\u05c7]*(?![\u05d0-\u05ea])', u'ה׳', v)   # the Shem is written ה׳
    v = v.strip().rstrip(u':׃').strip() + u'׃'                  # a few pesukim in the source text lack the sof pasuk, or have a plain colon
    return re.sub(u'\u05be +', u'\u05be', re.sub(' +', ' ', v)).strip()   # no space after a maqaf where a ketiv was dropped
out = []
for P, LL in sorted(D.PSK.items()):
  for k, lab, b, pk, pss in LL:
      d = book(b)
      if pk is None:                           # a whole kriya that the Mishnah names: from the beginning of its parsha to the end
          ks, nums, vs = list(d.keys()), [], []
          for pp, a, z in pss:
              rng = ks[ks.index((pp, a)):ks.index((pp, z)) + 1]
              assert all(x[0] == pp for x in rng), (b, pp, a, z)
              for n, x in enumerate(rng):
                  nums.append((pp + ', ' if n == 0 and pp != pss[0][0] else '') + x[1]); vs.append(clean(d[x]))
          f, l = pss[0], pss[-1]
          ref = u'%s %s, %s–%s' % (b, f[0], f[1], l[2]) if f[0] == l[0] else u'%s %s, %s – %s, %s' % (b, f[0], f[1], l[0], l[2])
          out.append({'p': P, 'm': k, 'label': lab, 'ref': ref, 'pss': nums, 'verses': vs, 'kriya': 1}); continue
      for ps in pss:
          assert (pk, ps) in d, (b, pk, ps)
      idx = [list(d.keys()).index((pk, ps)) for ps in pss]
      parts, i = [], 0
      while i < len(pss):                      # consecutive pesukim become a range (יז–יט), others are listed (יג, טו)
          j = i
          while j + 1 < len(pss) and idx[j + 1] == idx[j] + 1: j += 1
          parts.append(pss[i] if j == i else u'%s–%s' % (pss[i], pss[j])); i = j + 1
      out.append({'p': P, 'm': k, 'label': lab, 'ref': u'%s %s, %s' % (b, pk, u', '.join(parts)), 'pss': pss, 'verses': [clean(d[(pk, ps)]) for ps in pss]})

json.dump(out, io.open(os.path.join(ROOT, SLUG, 'pesukim.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for o in out: print(o['p'], o['m'], o['ref'], '|', ' / '.join(o['verses'])[:150])
