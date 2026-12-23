import json,glob,re,sys
kn=json.load(open('in/kn.json'))
M={}
for f in sorted(glob.glob('rc/mm_*.json'),key=lambda f:int(re.search(r'(\d+)',f.split('/')[-1]).group(1))):
    d=json.load(open(f))
    for m in d['marks']:
        p=m.get('perek') or 1
        M.setdefault(int(p),[]).append((d['page'],m))
for p in range(1,10):
    notes=[x for x in kn if x['perek']==p]; mk=M.get(p,[])
    print(p,'notes',len(notes),'marks',len(mk), 'OK' if len(notes)==len(mk) else 'MISMATCH')
    if len(notes)==len(mk) and p>1 and '--write' in sys.argv:
        for n,(pg,m) in zip(notes,mk):
            n['ol']=n['l']; n['l']=m['l']; n['kb']=m.get('before',''); n['ka']=m.get('after',''); n['pg']=pg
    if '--show' in sys.argv and p==int(sys.argv[-1]):
        for i in range(max(len(notes),len(mk))):
            a=notes[i] if i<len(notes) else {}; b=mk[i] if i<len(mk) else (0,{})
            print(i,a.get('siman'),a.get('l'),a.get('dh','')[:25],'|',b[0],b[1].get('siman'),b[1].get('l'),b[1].get('after','')[:25])
if '--write' in sys.argv: json.dump(kn,open('in/kn.json','w',encoding='utf-8'),ensure_ascii=False)
