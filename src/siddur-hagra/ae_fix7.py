# סדר: כל ההושענות (יום א׳ עד הושענא רבה) ואחריהן חבטת הערבה, שמחת בית השואבה, שמיני עצרת ושמחת תורה – כסדר אזור אליהו (עמ' 424–444)
import json
D=json.load(open('sec9.json'))
ix=lambda name,typ=('h','title'),start=0: next(k for k in range(start,len(D)) if D[k][0] in typ and D[k][1]==name)
a=ix('סדר שמחת בית השואבה'); b=ix('ליום ב׳')
if a<b:
    blk=D[a:b]; del D[a:b]
    if D[a-1]==['note','וחובטין הערבה בקרקע. קדיש שלם.']: D[a-1]=['note','קדיש שלם']
    h=ix('להושענא רבה'); c=ix('חנוכה',('title',),h)
    D[c:c]=[['note','וחובטין הערבה בקרקע. קדיש שלם.']]+blk
    json.dump(D,open('sec9.json','w'),ensure_ascii=False); print('ae_fix7: moved',len(blk))
else: print('ae_fix7: ok')
