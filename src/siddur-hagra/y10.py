import json,re
from cfix import apply
MK='[֑-ׇ]'; st=lambda x:re.sub(MK,'',x)
S=json.load(open('sec10.json')); out=[]
for i,(t,x) in enumerate(S):
    # drop stray 'שים שלום' directly after the Avinu Malkeinu heading/note
    if isinstance(x,str) and st(x).startswith('שים שלום') and out and out[-1][0]=='note' and 'אבינו מלכנו' in out[-1][1]: continue
    if isinstance(x,str) and st(x).startswith('קם רבי שמעון סליק ידוי'): continue
    out.append([t,x])
json.dump(out,open('sec10.json','w'),ensure_ascii=False)
apply('sec10.json',[('שהם משתחוים להבל וריק ומתפללים אל אל לא יושיע','(שֶׁהֵם מִשְׁתַּחֲוִים לְהֶבֶל וָרִיק וּמִתְפַּלְלִים אֶל אֵל לֹא יוֹשִׁיעַ)'),('ומושב יקרו ומבשמים ממעל','וְכִסֵּא כְבוֹדוֹ בַּשָּׁמַיִם מִמַּעַל'),('ומושב יקרו בשמים ממעל','וְכִסֵּא כְבוֹדוֹ בַּשָּׁמַיִם מִמַּעַל'),('מלוך על כל העולם כלו בכבודך','מְלוֹךְ עַל כָּל הָעוֹלָם (כֻּלּוֹ) בִּכְבוֹדֶךָ')])
