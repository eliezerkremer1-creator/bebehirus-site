# Usage: python -I transcribe.py <work dir> <ct2 model dir> [one.wav] ; resumable, skips finished shiurim
import json,os,sys,collections,time,subprocess
import numpy as np
from faster_whisper import WhisperModel,BatchedInferencePipeline
work,mdl=sys.argv[1:3]
P=BatchedInferencePipeline(WhisperModel(mdl,device='cpu',compute_type='int8',cpu_threads=4))
def run(f):
    f=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    seg,_=P.transcribe(f,language='he',beam_size=1,batch_size=4,without_timestamps=False,condition_on_previous_text=False)
    return [{'s':round(s.start,2),'e':round(s.end,2),'t':s.text.strip(),'lp':round(s.avg_logprob,3)} for s in seg]
if len(sys.argv)>3:
    t=time.time(); r=run(sys.argv[3]); print('%.0f sec'%(time.time()-t)); [print(x) for x in r]; sys.exit()
os.chdir(work); os.makedirs('tr',exist_ok=True); by=collections.OrderedDict()
for l in open('manifest.jsonl'):
    m=json.loads(l); by.setdefault(m['speaker'],[]).append(m)
for v in by.values(): v.sort(key=lambda m:m['minutes'])
order=[v[k] for k in range(max(map(len,by.values()))) for v in by.values() if k<len(v)]  # one of each speaker first
for m in order:
    o='tr/%d.json'%m['id']
    if os.path.exists(o): continue
    t=time.time(); r=run('full/%d.mp3'%m['id'])
    json.dump(r,open(o+'.part','w'),ensure_ascii=False); os.rename(o+'.part',o)
    print(m['id'],m['name'],m['minutes'],'min of audio in %.1f'%((time.time()-t)/60),flush=True)
print('ALL DONE')
