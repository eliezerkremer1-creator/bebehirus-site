import subprocess,re,sys,os
R='otz/otzaria-library'
B='extraBooks/SefariaToOtzria/sefaria_export/ספרים/אוצריא/'
paths=[l.strip() for l in open('files_list.txt') if l.startswith(B)]
want=sys.argv[1:]
for w in want:
    m=[p for p in paths if p.endswith('/'+w+'.txt')]
    if not m: print('none',w); continue
    p=m[0]
    t=subprocess.run(['git','-C',R,'show','HEAD:'+p],capture_output=True).stdout.decode()
    t=re.sub(r'<[^>]+>','',t)
    t=re.sub('[֑-ֽ֯]','',t)  # drop taamim + meteg
    open('src/'+w+'.txt','w').write(t)
    open('src/'+w+'.plain','w').write(re.sub('[֑-ׇ]','',t))
    print(w,len(t))
