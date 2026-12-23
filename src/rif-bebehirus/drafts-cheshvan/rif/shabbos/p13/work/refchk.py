import re,sys
sys.path.insert(0,'/home/claude/rif/shabbos/p13/work')
import q
HEB={c:i for i,c in enumerate('אבגדהוזחטיכלמנסעפצקרשת',1)}
def hn(s):
    s=s.replace('"','').replace("'",'').replace('״','').replace('׳','')
    v=0
    for c in s:
        if c in 'אבגדהוזחט': v+='אבגדהוזחט'.index(c)+1
        elif c in 'יכלמנסעפצ': v+=10*('יכלמנסעפצ'.index(c)+1)
        elif c in 'קרשת': v+=100*('קרשת'.index(c)+1)
    return v
CH={'יו"ד':'yd','אה"ע':'eh','חו"מ':'cm'}
def rng(s):
    s=s.strip()
    if '-' in s:
        a,b=s.split('-',1); return list(range(hn(a),hn(b)+1))
    return [hn(s)]
def show(ref):
    out=[]
    for part in ref.split(' · '):
        part=part.strip()
        m=re.match(r'שו"ע\s+(יו"ד|אה"ע|חו"מ)?\s*(.*)$',part)
        if m:
            ch=CH.get(m.group(1),'oc'); rest=m.group(2)
            rest=re.sub(r'\(.*?\)','',rest)
            for grp in rest.split(';'):
                toks=grp.strip().split(' ',1)
                if len(toks)<2: out.append(('ERR',part)); continue
                sim=hn(toks[0])
                for se in re.split(r',\s*',toks[1]):
                    for x in rng(se):
                        t=q.sa(ch,sim,x); out.append((f'SA {ch} {sim}:{x}',(t or 'NONE')[:110]))
            continue
        m=re.match(r'רמב"ם\s+(.*?)\s+([א-ת"\']+,[^;]*(?:;.*)?)$',part)
        if m:
            h=m.group(1); h={'יו"ט':'שביתת יום טוב','מלכים':'מלכים ומלחמות','עבודה זרה':'עבודה זרה וחוקות הגויים','סנהדרין':'סנהדרין והעונשין המסורין להם'}.get(h,h)
            for grp in m.group(2).split(';'):
                p,hs=grp.strip().split(',',1)
                for x in rng(hs):
                    try: t=q.rmb(h,hn(p),x)
                    except Exception as e: t='ERR '+str(e)
                    out.append((f'Rmb {h} {hn(p)}:{x}',(t or 'NONE')[:110]))
            continue
        out.append(('UNPARSED',part))
    return out
for n,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    if '^^' not in l: continue
    txt,ref=l.rstrip('\n').split('^^',1)
    txt=re.sub(r'<<.*?>>','',txt)
    print(f'=== L{n}: {txt[-70:]}')
    for k,v in show(ref): print('    ',k,'::',v)
