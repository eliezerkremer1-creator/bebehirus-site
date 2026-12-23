import json,sys,collections
N={'ber':('ברכות','מַסֶּכֶת בְּרָכוֹת'),'zev':('זבחים','מַסֶּכֶת זְבָחִים'),'men':('מנחות','מַסֶּכֶת מְנָחוֹת'),'chul':('חולין','מַסֶּכֶת חֻלִּין'),'bech':('בכורות','מַסֶּכֶת בְּכוֹרוֹת'),'ara':('ערכין','מַסֶּכֶת עֲרָכִין'),'tem':('תמורה','מַסֶּכֶת תְּמוּרָה'),'ker':('כריתות','מַסֶּכֶת כְּרֵיתוֹת'),'mei':('מעילה','מַסֶּכֶת מְעִילָה'),'tam':('תמיד','מַסֶּכֶת תָּמִיד'),'nid':('נדה','מַסֶּכֶת נִדָּה')}
mk=sys.argv[1]; j=json.load(open('/home/claude/tools/qjobs.json'))
d=collections.OrderedDict()
for b,n,a,z,c in j:
    if b.rstrip('0123456789')==mk: d.setdefault(b,[]).append(f'q/{n}.txt')
out=[f'{mk}|{N[mk][0]}|{N[mk][1]}']+[f'{b}|{",".join(v)}' for b,v in d.items()]
open(f'/home/claude/cb/lines/lists/{mk}.txt','w').write('\n'.join(out)+'\n')
