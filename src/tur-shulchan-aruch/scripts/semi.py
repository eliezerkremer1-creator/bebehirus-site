import re,sys,subprocess,json
# usage: semi.py S groups.json  -> prints DSL; groups: list of [keyword, label, ref or ""]
S=sys.argv[1]; G=json.load(open(sys.argv[2]))
raw=subprocess.run(['python3','../scripts/show.py','tur',S,S],cwd='/home/claude/tur/src',capture_output=True,text=True).stdout
t=raw.split('\n',1)[1].split('-----')[0]
t=t.replace('"','״').replace("'",'׳')
t=re.sub(r'^\s*\(א\)\s*(הלכות[^\n]*?\s{2,})?','',t)
t=re.sub(r'\((?:בראשית|שמות|ויקרא|במדבר|דברים|תהילים|ישעיהו|ירמיהו|יחזקאל|זכריה|הושע|יואל|עמוס|מיכה|משלי|איוב|דניאל|שמואל [אב]|מלכים [אב]|נחמיה|עזרא|דברי הימים [אב]|יונה|נחום|חבקוק|צפניה|חגי|מלאכי|עובדיה|אסתר|רות|איכה|קהלת|שיר השירים)[^)]*\)','',t)
D=json.load(open('/home/claude/tur/scripts/abbr.json'))
def rep(m):
    w=m.group(0)
    if w in D: return D[w]
    # prefix handling
    for p in ['ו','ב','ל','מ','ה','ש','כ','וב','ול','וה','וכ','ומ','וש','שב','מב','לב','דב','ד']:
        if w.startswith(p) and w[len(p):] in D and not D[w[len(p):]].startswith(p):
            return p+D[w[len(p):]]
    return w
t=re.sub(r'[^\s()\[\]]*[״׳][^\s()\[\]:.,]*',rep,t)
parts=[p.strip() for p in re.split(r'\s{3,}|:\s+',t) if p.strip()]
out=[]
for p in parts:
    for kw,lab,ref in G:
        if p.startswith(kw):
            out.append('#G '+lab); 
            if ref: p=p+' @@ '+ref
            break
    out.append('L '+p)
print('\n'.join(out))
