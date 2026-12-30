# Usage: python3 -I pack.py <work dir> <fleurs dir> <out.zip> ; cuts the corrected pieces into small files for the full training
import json,glob,os,sys,subprocess,shutil,zipfile,random
from concurrent.futures import ThreadPoolExecutor
work,fl,out=sys.argv[1:4]; os.chdir(work); shutil.rmtree('pack',ignore_errors=True); os.makedirs('pack/a'); rows=[];jobs=[]
SUNG={'177237','176328','174425','172818','169755'}
def cut(src,s,e,dst): subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','%.2f'%max(0,s),'-t','%.2f'%(e-s),'-i',src,'-ar','16000','-ac','1','-c:a','libopus','-b:a','24k',dst],check=True)
for f in sorted(glob.glob('fixed/*.json')):
    i=os.path.basename(f)[:-5]; r=[x for x in json.load(open(f)) if x['score']>=78 and 2<x['e']-x['s']<29]
    if i in SUNG: random.Random(int(i)).shuffle(r); r=r[:len(r)//2]
    for x in r:
        n='a/%s_%d.ogg'%(i,int(x['s']*100)); jobs.append(('full/%s.mp3'%i,x['s']-.15,x['e']+.2,'pack/'+n)); rows.append({'f':n,'t':x['t'],'k':'plain' if i=='plain' else 'sung' if i in SUNG else 'speech'})
test=[]
for k,t in json.load(open('test/refs.json')).items(): n='a/test_%s.ogg'%k; jobs.append(('samples/%s.wav'%k,0,29.5,'pack/'+n)); jobs.append(('samples/%s.wav'%k,29.5,40,'pack/'+n[:-4]+'b.ogg')); test.append({'f':[n,n[:-4]+'b.ogg'],'t':t,'k':'shiurim'})
ref={l.split('\t')[1]:l.split('\t')[2] for l in open(fl+'/dev.tsv')}
for f in sorted(glob.glob(fl+'/w16/*.wav'))[:25]: b=os.path.basename(f); n='a/test_%s.ogg'%b[:-4]; jobs.append((f,0,29.5,'pack/'+n)); test.append({'f':[n],'t':ref[b],'k':'modern'})
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j:cut(*j),jobs))
json.dump({'train':rows,'test':test},open('pack/data.json','w'),ensure_ascii=False)
z=zipfile.ZipFile(out,'w',zipfile.ZIP_STORED)
for r,_,fs in os.walk('pack'):
    for f in fs: p=os.path.join(r,f); z.write(p,os.path.relpath(p,'pack'))
z.close(); print(len(rows),'pieces',len(test),'tests','%.1f MB'%(os.path.getsize(out)/1e6))
