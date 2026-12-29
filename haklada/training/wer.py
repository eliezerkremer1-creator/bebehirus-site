import sys,subprocess,json,re,time,csv
tsv,port,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
def norm(t): return re.sub(r'[^\u05d0-\u05eaA-Za-z0-9 ]','',t.replace('-',' ')).split()
def ed(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
rows=[];seen=set()
for l in open(tsv,encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if p[1] in seen: continue
    seen.add(p[1]); rows.append(p)
    if len(rows)>=n: break
E=N=0;T=A=0
for p in rows:
    f='w16/'+p[1]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','dev/'+p[1],'-ar','16000','-ac','1','-c:a','pcm_s16le',f],check=True)
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    t=time.time(); r=subprocess.run(['curl','-s','-m','300','http://127.0.0.1:%s/inference'%port,'-F','file=@'+f,'-F','response_format=json','-F','language=he','-F','temperature=0.0'],capture_output=True,text=True).stdout
    T+=time.time()-t;A+=dur
    try: out=json.loads(r)['text']
    except Exception: out=''
    a,b=norm(p[2]),norm(out); E+=ed(a,b);N+=len(a)
print('clips %d  audio %.0fs  compute %.0fs  speed x%.2f  word errors %.1f%%'%(len(rows),A,T,A/T,100*E/N))
