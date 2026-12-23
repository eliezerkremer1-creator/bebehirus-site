import re,sys,difflib
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
mine,raw=sys.argv[1],sys.argv[2]
def words_mine(t):
    out=[]
    for ln in t.split('\n'):
        if ln.startswith(('%','@','&')) or ln.startswith('#'): continue
        ln=re.sub(r'<<.*?>>','',ln)
        ln=re.sub(r'\^\^.*$','',ln)
        ln=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',ln)
        ln=re.sub(r'\{[^}]*\}','',ln)
        ln=ln.replace('**','')
        out.append(ln)
    return norm(' '.join(out))
def norm(s):
    s=re.sub(r'[^א-ת"\' ]',' ',s)
    return [w.strip('"') for w in s.split() if w.strip('"\'')]
def words_raw(t):
    t=re.sub(r'^@.*$','',t,flags=re.M)
    t=re.sub(r'\[(מתני\'|גמ\')\]','',t)
    t=re.sub(r'\[([^\]]*)\]',r'\1',t)
    t=re.sub(r'\((?:[^()]*?(?:דף|\d|[א-ת]+ [א-ת״׳]+:[א-ת״׳]+)[^()]*?)\)','',t)
    t=re.sub(r'\((בראשית|שמות|ויקרא|במדבר|דברים|ישעיה|ישעיהו|ירמיה|ירמיהו|יחזקאל|תהלים|תהילים|מלאכי|זכריה|שמואל|מלכים|הושע|מיכה|קהלת|נחמיה|דניאל|איוב|יהושע|שופטים)[^)]*\)','',t)
    t=re.sub(r'\([א-ת]{1,3}[.:]\)','',t)
    t=re.sub(r'\((?:מכילתין|דה"ב|דה"א|ש"א|ש"ב|מ"א|מ"ב|יהושע|משלי|איכה|רות|אסתר|עזרא|שיר)[^()]*\)','',t)
    return norm(t)
a=words_raw(open(raw).read()); b=words_mine(open(mine).read())
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,'RAW:',' '.join(a[i1:i2]),'| MINE:',' '.join(b[j1:j2]))
