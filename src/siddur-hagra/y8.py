import json,re
MK='[֑-ׇ]'; st=lambda x:re.sub(MK,'',x)
for fn in ('sec8.json','sec9.json'):
    S=json.load(open(fn)); out=[]
    for t,x in S:
        if isinstance(x,str) and t=='t' and st(x).startswith('נעריצך ונקדישך') and not (out and 'נעריצך' in str(out[-1][1])):
            out.append(['note','לדעת הגר"א "נעריצך" עד "ואמר" אינו אומר רק הש"ץ לבד, והציבור שותקין ושומעין (מעשה רב סי׳ מד; אישי ישראל ואזור אליהו). וכן "כבודו" ו"ממקומו".'])
        out.append([t,x])
    json.dump(out,open(fn,'w'),ensure_ascii=False)
# no birchas kohanim at Shabbos mincha (IY p289)
S=json.load(open('sec8.json'))
a=[i for i,(t,x) in enumerate(S) if x=='מנחה לשבת'][0]
b=next(i for i in range(a,len(S)) if S[i]==['h','ברכת כהנים'])
c=next(i for i in range(b+1,len(S)) if S[i][0]=='h')
if S[c][1]=='שים שלום': S=S[:b]+S[c:]
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
S=json.load(open('sec8.json'))
S=[['t',x] if (t=='note' and x.strip()=='כן תהיה לנו:') else [t,x] for t,x in S]
json.dump(S,open('sec8.json','w'),ensure_ascii=False)
