#!/usr/bin/env python3
# print every ^^ ref in a rif file with the looked-up texts
import re,sys,subprocess,os
sys.argv_save=sys.argv
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec=importlib.util.spec_from_file_location('lkm',os.path.join(os.path.dirname(os.path.abspath(__file__)),'lkmod.py'))
lk=importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
CH={'יו"ד':'yd','אה"ע':'eh','חו"מ':'cm','או"ח':'oc'}
RM={'ק"ש':'קריאת שמע','תפלה':'תפילה וברכת','יו"ט':'שביתת יום טוב','יום טוב':'שביתת יום טוב','שבת':'הלכות שבת','עירובין':'הלכות עירובין','חנוכה':'מגילה וחנוכה','תפילין':'תפילין ומזוזה','ספר תורה':'תפילין ומזוזה','מלכים':'מלכים ומלחמות','רוצח':'רוצח ושמירת','מלוה ולוה':'מלווה ולווה','תעניות':'תעניות','ברכות':'הלכות ברכות','אבל':'הלכות אבל','שביתת עשור':'שביתת עשור','סנהדרין':'סנהדרין','טומאת מת':'טומאת מת','גזילה':'גזילה ואבידה','שאלה':'שאלה ופיקדון','נזקי ממון':'נזקי ממון','חובל':'חובל ומזיק','עבודה זרה':'עבודה זרה','ע"ז':'עבודה זרה','כלאים':'כלאים','מתנות עניים':'מתנות עניים'}
def rng(s):
    out=[]
    for part in re.split(r'[,،]\s*',s):
        part=part.strip().rstrip("'")
        m=re.match(r"(\S+?)'?-(\S+)",part)
        if m: a,b=lk.h2i(m.group(1)),lk.h2i(m.group(2)); out+=list(range(a,b+1))
        elif part: out.append(lk.h2i(part))
    return out
def show_sa(seg):
    seg=seg.strip(); ch='oc'
    m=re.match(r'(?:שו"ע|רמ"א|שו"ע ורמ"א)\s+(.*)',seg); 
    if not m: return
    rest=m.group(1)
    for k,v in CH.items():
        if rest.startswith(k): ch=v; rest=rest[len(k):].strip()
    # siman seif[, seif][; siman seif]
    for grp in re.split(r';|, (?=[א-ת"]+ [א-ת"\']+\'?)',rest):
        p=grp.strip().split(None,1)
        if len(p)<2: print('   ?',grp); continue
        si=lk.h2i(p[0]); 
        try: body=lk.sa(ch)[si]
        except KeyError: print('   !! NO SIMAN',ch,p[0]); continue
        ss=lk.seifs(body)
        for se in rng(p[1]):
            print('   SA %s %s:%s ::'%(ch,p[0],se), (ss.get(se) or '!!NONE')[:W])
def show_rmb(seg):
    m=re.match(r'רמב"ם\s+(.*)',seg.strip())
    if not m: return
    rest=m.group(1); mm=re.match(r'(.*?)\s+([א-ת]+,.*)',rest)
    if not mm: print('   ?',seg); return
    name,locs=mm.group(1),mm.group(2)
    sub=RM.get(name,name)
    try: D=lk.rmb(sub)
    except SystemExit: print('   !! no rambam file',name); return
    for loc in re.split(r';\s*',locs):
        if ',' not in loc: continue
        p,h=loc.split(',',1)
        for x in rng(h):
            print('   RMB %s %s,%s ::'%(name,p,x),(D.get(lk.h2i(p),{}).get(x) or '!!NONE')[:W])
W=int(os.environ.get('W','260'))
lines=open(sys.argv[1]).read().split('\n')
for i,l in enumerate(lines):
    if '^^' in l:
        txt,ref=l.split('^^',1)
        txt=re.sub(r'<<[^>]*>>','',txt)
        print('%d: %s'%(i+1,txt[-90:]),'  ^^',ref)
        for seg in ref.split('·'):
            seg=seg.strip()
            if seg.startswith('רמב"ם'): show_rmb(seg)
            else: show_sa(seg)
