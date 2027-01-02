import importlib,sys,re
sys.path.insert(0,'.')
PAT=re.compile(u"אפילו|אפי'|לאו דוקא|דוקא|שמא |מפני ש|לפי ש|דהא |משום|שהרי|גזיר|לומר לך|והכי קאמר|וכמה|אף על פי|ואע|והוא ש|ובלבד|כדי ש|מבעוד יום|שאין |שלא י|דכתיב|שנאמר|הלכה|וקא משמע|לאשמועינן|כלומר|ש[א-ת]+ין ")
sl=sys.argv[1]; m=importlib.import_module('data_'+sl)
pk=[int(x) for x in sys.argv[2:]] or sorted(m.GUF)
n=0
for p in pk:
    for ms in sorted(m.GUF[p]):
        for i,(a,g) in enumerate(m.GUF[p][ms]):
            if PAT.search(g):
                n+=1; print("%d:%d#%d [%s] – %s"%(p,ms,i,a,g))
print(n,file=sys.stderr)
