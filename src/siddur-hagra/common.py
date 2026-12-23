import json,re,unicodedata as u,sys
sys.path.insert(0,'/home/claude/siddur'); sys.path.insert(0,'/home/claude/sef')
from pas import verses
from sp import sp
N=lambda s:u.normalize('NFD',s)
L=N(open("/tmp/Otzaria_otzaria-library/MoreBooks/ספרים/אוצריא/סדר התפילה/סידור/סידור אשכנז.txt",encoding='utf8').read()).split('\n')
g=lambda i:re.sub(r'<[^>]+>','',L[i-1]).strip()
def P(ref): return ' '.join(N(x).replace('ׇ','ָ').replace('׃',':') for x in verses(ref))
S=[]
T=lambda x:S.append(('t',N(x))); note=lambda x:S.append(('note',x)); title=lambda x:S.append(('title',x)); h=lambda x:S.append(('h',x)); ps=lambda x:S.append(('pasuk',x)); sm=lambda x:S.append(('small',N(x))); big=lambda x:S.append(('big',N(x)))
def merge(items):
    out=[]
    for t,x in items:
        if t=='small' and len(x)<90 and out and out[-1][0]=='t' and not out[-1][1].rstrip().endswith(':'):
            out[-1]=('t',out[-1][1].rstrip()+' ('+x.strip()+') '); continue
        if t=='t' and out and out[-1][0]=='t' and out[-1][1].endswith(') ') and (len(x)<60 or re.match(r'^[\s,.:\-–]',x)):
            out[-1]=('t',out[-1][1]+x.lstrip(' ,')); continue
        out.append((t,x))
    return out
def SP(path,skip_notes=False,drop=(),as_small=False):
    for t,x in merge(sp(path)):
        if skip_notes and t=='note': continue
        if any(d in x for d in drop): continue
        if as_small and t=='t': t='small'
        S.append((t,x))
def sub(pat,rep,s):
    r=re.subn(N(pat),N(rep),s); assert r[1]>=1,(pat); return r[0]
def kad(a,b,c,d,e,extra=()):
    T(sub('יִתְגַּדַּל וְיִתְקַדַּשׁ','יִתְגַּדֵּל וְיִתְקַדֵּשׁ',g(a)).replace(N(' (אָמֵן)'),'')+' '+sub('כִרְעוּתֵהּ','כִּרְעוּתֵהּ',g(b)))
    T(g(c)+'. '+re.sub(N(r' וְיִתְהַלָּל'),'',g(d))+' '+g(e))
    for x in extra: T(g(x))
half=lambda:kad(507,508,509,510,511)
shalem=lambda:kad(597,598,599,600,601,(602,603,604))
yasom=lambda:kad(609,610,611,612,613,(614,615))
def aleinu():
    h('עלינו')
    T(sub('וּמוֹשַׁב יְקָרוֹ בַּשָּׁמַֽיִם','וְכִסֵּא כְבוֹדוֹ בַּשָּׁמַֽיִם',g(606)))
    t=g(607); T(t[:t.find(N('וְנֶאֱמַר'))].strip())
    h('קדיש יתום'); yasom()
s4=[tuple(x) for x in json.load(open('/home/claude/siddur/sec4.json'))]
def seg(a,b=None):
    i=s4.index(('h',a)); j=s4.index(('h',b)) if b else len(s4)
    return s4[i:j]
A_top=seg('אבות','קדושה')
A_ked=seg('קדושה','קדושת השם')
A_kh=[e for e in seg('קדושת השם','דעת') if not e[1].startswith('במוצאי')]
A_end=seg('עבודה')
def bottom(kind):
    x=list(A_end)
    a=x.index(('h','ברכת כהנים')); b=x.index(('h','שים שלום'))
    if kind=='maariv':
        x[a:b+2]=[('h','שלום'),('t',g(830))]
        k=x.index(('note','כשהחזן אומר מודים אומרים הקהל:')); del x[k:k+2]
    return x
def se_with(middle,kind,kedusha=None):
    S.extend(A_top)
    if kedusha: S.extend(kedusha)
    S.extend(A_kh); S.extend(merge(middle)); S.extend(bottom(kind))
def save(fn): json.dump(S,open(fn,'w'),ensure_ascii=False); print(fn,len(S))
SHKED=[('h','קדושה'),('note','בחזרת הש"ץ אומרים כאן קדושה (כבאישי ישראל עמ׳ 252–253):'),
('t',N('[נְקַדֵּשׁ אֶת שִׁמְךָ בָּעוֹלָם כְּשֵׁם שֶׁמַּקְדִּישִׁים אוֹתוֹ בִּשְׁמֵי מָרוֹם כַּכָּתוּב עַל יַד נְבִיאֶךָ] וְקָרָא זֶה אֶל זֶה וְאָמַר:')),
('note','קהל וחזן:'),('t',N('קָדוֹשׁ קָדוֹשׁ קָדוֹשׁ יְהֹוָה צְבָאוֹת מְלֹא כָל הָאָרֶץ כְּבוֹדוֹ:')),
('note','חזן:'),('t',N('אָז בְּקוֹל רַעַשׁ גָּדוֹל אַדִּיר וְחָזָק מַשְׁמִיעִים קוֹל מִתְנַשְּׂאִים לְעֻמַּת שְׂרָפִים לְעֻמָּתָם בָּרוּךְ יֹאמֵרוּ:')),
('note','קהל וחזן:'),('t',N('בָּרוּךְ כְּבוֹד יְהֹוָה מִמְּקוֹמוֹ:')),
('note','חזן:'),('t',N('מִמְּקוֹמְךָ מַלְכֵּנוּ תוֹפִיעַ וְתִמְלוֹךְ עָלֵינוּ כִּי מְחַכִּים אֲנַחְנוּ לָךְ. מָתַי תִּמְלוֹךְ בְּצִיּוֹן בְּקָרוֹב בְּיָמֵינוּ לְעוֹלָם וָעֶד תִּשְׁכּוֹן. תִּתְגַּדַּל וְתִתְקַדַּשׁ בְּתוֹךְ יְרוּשָׁלַיִם עִירְךָ לְדוֹר וָדוֹר וּלְנֵצַח נְצָחִים. וְעֵינֵינוּ תִרְאֶינָה מַלְכוּתֶךָ כַּדָּבָר הָאָמוּר בְּשִׁירֵי עֻזֶּךָ עַל יְדֵי דָוִד מְשִׁיחַ צִדְקֶךָ:')),
('note','קהל וחזן:'),('t',N('יִמְלֹךְ יְהֹוָה לְעוֹלָם אֱלֹהַיִךְ צִיּוֹן לְדֹר וָדֹר הַלְלוּיָהּ:')),
('note','חזן:'),('t',N('לְדוֹר וָדוֹר נַגִּיד גָּדְלֶךָ וּלְנֵצַח נְצָחִים קְדֻשָּׁתְךָ נַקְדִּישׁ וְשִׁבְחֲךָ אֱלֹהֵינוּ מִפִּינוּ לֹא יָמוּשׁ לְעוֹלָם וָעֶד כִּי אֵל מֶלֶךְ גָּדוֹל וְקָדוֹשׁ אָתָּה. בָּרוּךְ אַתָּה יְהֹוָה הָאֵל הַקָּדוֹשׁ:'))]
