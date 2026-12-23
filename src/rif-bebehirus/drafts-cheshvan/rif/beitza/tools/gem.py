import json,re,sys,os,urllib.request,urllib.parse
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/gem/'
EN={'ביצה':'Beitzah','תענית':'Taanit','מגילה':'Megillah','עירובין':'Eruvin','שבת':'Shabbat','פסחים':'Pesachim','ראש השנה':'Rosh_Hashanah','סוכה':'Sukkah','יומא':'Yoma','ברכות':'Berakhot','מועד קטן':'Moed_Katan','נדה':'Niddah','חולין':'Chullin','בבא קמא':'Bava_Kamma','קידושין':'Kiddushin','סוטה':'Sotah','נדרים':'Nedarim','גיטין':'Gittin','בבא בתרא':'Bava_Batra','סנהדרין':'Sanhedrin','עבודה זרה':'Avodah_Zarah','יבמות':'Yevamot','כתובות':'Ketubot','שבועות':'Shevuot','מכות':'Makkot','זבחים':'Zevachim','מנחות':'Menachot','בכורות':'Bekhorot','ערכין':'Arakhin','בבא מציעא':'Bava_Metzia','חגיגה':'Chagigah'}
def get(mas,daf):
    ref=f"{EN.get(mas,mas)}.{daf}"
    fn=SP+ref+'.txt'
    if os.path.exists(fn): return open(fn).read()
    u="https://www.sefaria.org/api/v3/texts/"+urllib.parse.quote(ref)+"?version=hebrew"
    d=json.load(urllib.request.urlopen(u))
    t=d['versions'][0]['text']; t=' '.join(t) if isinstance(t,list) else t
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t)
    open(fn,'w').write(t); return t
if __name__=='__main__':
    mas,daf=sys.argv[1],sys.argv[2]
    t=get(mas,daf)
    if len(sys.argv)>3:
        for kw in sys.argv[3:]:
            for m in re.finditer(re.escape(kw),t): print('...',t[max(0,m.start()-150):m.end()+150],'\n')
    else: print(t)
