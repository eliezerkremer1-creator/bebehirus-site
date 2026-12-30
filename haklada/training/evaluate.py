# Usage: python -I evaluate.py <work dir> <ct2 model dir> <name> [fleurs dir] ; word errors on the pieces kept aside
import json,os,re,sys,subprocess,glob,csv
import numpy as np
from faster_whisper import WhisperModel
work,mdl,name=sys.argv[1:4]; m=WhisperModel(mdl,device='cpu',compute_type='int8',cpu_threads=4)
def au(f,sec=None): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f]+(['-t',str(sec)] if sec else [])+['-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
def hear(f,sec=None): return ' '.join(s.text.strip() for s in m.transcribe(au(f,sec),language='he',beam_size=5,condition_on_previous_text=False)[0])
nz=lambda s:re.sub(r'[^א-ת0-9a-z ]','',re.sub('[-־]',' ',s.lower())).split()
def wer(r,h,free_end=False):
    r,h=nz(r),nz(h); d=list(range(len(h)+1))
    for i,a in enumerate(r,1):
        p,d[0]=d[0],i
        for j,b in enumerate(h,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(a!=b))
    return (min(d) if free_end else d[-1]),len(r)
E=N=0; out={}
for k,r in json.load(open(work+'/test/refs.json')).items():
    h=hear(work+'/samples/%s.wav'%k,40); e,n=wer(r,h,True); E+=e;N+=n; out[k]=h; print('%s  %d/%d = %.0f%%'%(k,e,n,100*e/n),flush=True); print('   ',h[:350])
print('SHIURIM %s: %.1f%% word errors'%(name,100*E/N),flush=True); json.dump(out,open(work+'/test/%s.json'%name,'w'),ensure_ascii=False,indent=0)
if len(sys.argv)>4:
    E=N=0; ref={l.split('\t')[1]:l.split('\t')[2] for l in open(sys.argv[4]+'/dev.tsv')}
    for f in sorted(glob.glob(sys.argv[4]+'/w16/*.wav'))[:25]:
        e,n=wer(ref[os.path.basename(f)],hear(f)); E+=e;N+=n
    print('MODERN HEBREW %s: %.1f%% word errors'%(name,100*E/N))
