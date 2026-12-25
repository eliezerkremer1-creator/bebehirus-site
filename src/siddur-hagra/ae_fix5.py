# הוראות ההלל מאזור אליהו (עמ' 333, 338): בימים שמדלגין – רק הש"ץ מברך
import json
from verify_ae import cl
D=json.load(open('sec9.json'))
L=[l.split('|') for P in 'ABCD' for l in open(f'ae/part_{P}.md') if l.startswith('NOTE')]
def note(k): return next(p[3].strip() for p in L if len(p)>3 and k in p[3])
def find(p): return next(n for n,e in enumerate(D) if isinstance(e[1],str) and cl(p) in cl(e[1]))
a=note('אין מברכין לא לפניו ולא לאחריו'); b=note('אין הציבור מברכין "יהללוך"')
b=b.split(' (עי')[0]+':'
if not any(e[1]==a for e in D):
    n=find('וצונו לקרוא את ההלל'); D.insert(n,['note',a])
if not any(e[1]==b for e in D):
    n=find('יהללוך יהוה אלהינו כל מעשיך וחסידיך'); D.insert(n,['note',b])
json.dump(D,open('sec9.json','w'),ensure_ascii=False)
