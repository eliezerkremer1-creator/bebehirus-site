import json,re,sys
u=json.load(open('/home/claude/shb/units.json'))
for am in sys.argv[1:]:
    print('=====',am)
    print(' '.join(g['html'] for g in u['gemara'] if g['amud']==am))
    print('--- rashi')
    print(' '.join((r['dh']+'. '+r['text']) for r in u['rashi'] if r['amud']==am))
