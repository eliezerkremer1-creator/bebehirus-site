import re,sys
sys.path.insert(0,'/home/claude/rif/mk/work/lib')
import srcs
RMB={'יו"ט':'שביתת יום טוב','אבל':'אבל','שמיטה':'שמיטה ויובל','כלאים':'כלאים','טומאת מת':'טומאת מת','טומאת צרעת':'טומאת צרעת','בכורות':'בכורות','עבדים':'עבדים','שבת':'שבת','ת"ת':'תלמוד תורה','תלמוד תורה':'תלמוד תורה','תפלה':'תפילה וברכת כהנים','נזירות':'נזירות','נדרים':'נדרים','סנהדרין':'סנהדרין והעונשין המסורין להם','ציצית':'ציצית','תפילין':'תפילין ומזוזה וספר תורה','אישות':'אישות','חגיגה':'חגיגה','עירובין':'עירובין','מילה':'מילה','דעות':'דעות','יבום':'יבום וחליצה','תעניות':'תעניות','שופר':'שופר וסוכה ולולב','ברכות':'ברכות','טומאת אוכלים':'טומאת אוכלים','מקואות':'מקואות','ביאת מקדש':'ביאת מקדש','מחוסרי כפרה':'מחוסרי כפרה','גזילה':'גזילה ואבידה','עדות':'עדות','חובל':'חובל ומזיק','מגילה':'מגילה וחנוכה','שאר אבות הטומאות':'שאר אבות הטומאות','תשובה':'תשובה','ממרים':'ממרים','ע"ז':'עבודה זרה וחוקות הגויים','מתנות עניים':'מתנות עניים','נחלות':'נחלות','שכירות':'שכירות','טוען':'טוען ונטען','רוצח':'רוצח ושמירת נפש','גירושין':'גירושין','מלכים':'מלכים ומלחמות','יסודי התורה':'יסודי התורה','אבילות':'אבל','תרומות':'תרומות','מכירה':'מכירה','שבועות':'שבועות'}
CH={'יו"ד':'yd','אה"ע':'eh','חו"מ':'cm','או"ח':'oc','אבה"ע':'eh'}
cache={}
def sa(ch,s,se):
    if ch not in cache: cache[ch]=srcs.sa_load(ch)
    return cache[ch].get((s,se))
rc={}
def rmb(h,c,hl):
    if h not in rc: rc[h]=srcs.rm_load(h)
    return rc[h].get((c,hl))
def heb(x): return x.replace('"','').replace("'",'').replace('״','').replace('׳','')
L2N={}
ab='אבגדהוזחטיכלמנסעפצקרשת'; val=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]
def num(s):
    return sum(val[ab.index(c)] for c in s if c in ab)
def toheb(n):
    out=''
    for v,c in sorted(zip(val,ab),reverse=True):
        while n>=v:
            if n in(15,16): out+= 'טו' if n==15 else 'טז'; n=0; break
            out+=c; n-=v
    return out
def seifs(spec):
    res=[]
    for part in re.split(r',\s*',spec):
        part=heb(part.strip())
        if '-' in part:
            a,b=part.split('-'); res+= [toheb(i) for i in range(num(a),num(b)+1)]
        elif part: res.append(part)
    return res
def parse(ref):
    out=[]
    for seg in ref.split(' · '):
        seg=seg.strip()
        m=re.match(r'(רמב"ם)\s+(.+?)\s+(\S+,\S+(?:,\s*\S+,\S+)*)$',seg) or re.match(r'(רמב"ם)\s+(.+?)\s+(\S+,\S+.*)$',seg)
        if m:
            h=m.group(2); hh=RMB.get(h,h)
            for cp in re.findall(r'([א-ת"\']+),([א-ת"\'\-]+)',m.group(3)):
                c=heb(cp[0])
                for hl in seifs(cp[1]): out.append(('RMB %s %s,%s'%(hh,c,hl),rmb(hh,c,hl)))
            continue
        m=re.match(r'(שו"ע ורמ"א|שו"ע|רמ"א|ר"מ)\s+(?:(יו"ד|אה"ע|חו"מ|או"ח|אבה"ע)\s+)?(.*)$',seg)
        if m:
            ch=CH.get(m.group(2),'oc')
            # "תקל"ח א', ו'" or "תר ב', תרי"ט א'"
            toks=re.findall(r"([א-ת\"]+)\s+((?:[א-ת\"'\-]+(?:,\s*(?=[א-ת\"']+'|[א-ת]'))?)+)",m.group(3))
            rest=m.group(3)
            # tokenise: siman followed by seif list
            items=re.split(r',\s*',rest)
            cur=None
            for it in items:
                w=it.split()
                if len(w)==2: cur=heb(w[0]); sp=w[1]
                else: sp=w[0]
                for se in seifs(sp): out.append(('SA-%s %s:%s'%(ch,cur,se),sa(ch,cur,se)))
            continue
        out.append(('??? '+seg,None))
    return out
if __name__=='__main__':
    f=sys.argv[1]
    for i,ln in enumerate(open(f).read().split('\n'),1):
        if '^^' in ln:
            body,ref=ln.split('^^',1)
            body=re.sub(r'<<.*?>>','',body)
            print('#### L%d: %s'%(i,body.strip()[-150:]))
            print('   REF:',ref)
            for k,t in parse(ref):
                print('   ['+k+']', (t or '*** MISSING ***')[:int(sys.argv[2]) if len(sys.argv)>2 else 700])
