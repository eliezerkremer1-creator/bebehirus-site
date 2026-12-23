import subprocess,re,json,os,sys
B="OnYourWayToOtzaria/ספרים/לא רלוונטי/תנך/"
T="OnYourWayToOtzaria/ספרים/לא ברור/תנך/תורה/תורה לפי פרקים (פרשנים)/"
TOR={"בראשית","שמות","ויקרא","במדבר","דברים"}
NEV={"יהושע","שופטים","שמואל א","שמואל ב","מלכים א","מלכים ב","ישעיהו","ירמיהו","יחזקאל","הושע","יואל","עמוס","עבדיה","יונה","מיכה","נחום","חבקוק","צפניה","חגי","זכריה","מלאכי"}
cache={}
def book(name):
    if name in cache: return cache[name]
    fn='/home/claude/work/src/tn_'+name.replace(' ','_')+'.txt'
    if not os.path.exists(fn):
        p=(T+name+'.txt') if name in TOR else (B+('נביאים' if name in NEV else 'כתובים')+'/'+name+'.txt')
        open(fn,'wb').write(subprocess.run(["git","-C","/tmp/otz","show","HEAD:"+p],capture_output=True).stdout)
    cache[name]=open(fn,encoding='utf8').read(); return cache[name]
def verse(name,ch,vs):
    t=book(name)
    m=re.search(r'<h2>[^<]*פרק-'+ch+r'</h2>(.*?)(?=<h2>|\Z)',t,re.S)
    m2=re.search(r'<h3>\{'+vs+r'\}</h3>\s*\n([^\n]*)',m.group(1))
    v=m2.group(1)
    v=re.sub(r'[֑-ֽ֯׀׃]','',v)
    v=re.sub(r'<[^>]+>','',v)
    v=re.sub(r'([וּלַבַכַמֵהַשֶׁ]*?)י[ְֱ]ה[ֹ]?ו[ִָ]ה',lambda m:'ה\'',v) if False else v
    def nm(m):
        pre=m.group(1)
        base=re.sub(r'[ְ-ׇ]','',pre)
        return {'':"ה'",'ל':"לַה'",'ב':"בַּה'",'ו':"וַה'",'כ':"כַּה'",'מ':"מֵה'",'ול':"וְלַה'",'וב':"וּבַה'",'ש':"שֶׁה'"}.get(base,pre+"ה'")
    v=re.sub(r'((?:[ולבכמש][ְ-ׇ]*){0,2})י[ְֱ]?ה[ֹ]?ו[ִָ]ה',nm,v)
    v=re.sub(r'\{[פס]\}','',v); v=re.sub(r'  +',' ',v).strip()
    return v
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,c,s=a.rsplit('|',2); print(n,c,s,'|',verse(n,c,s))
