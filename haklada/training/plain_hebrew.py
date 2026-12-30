# Usage: python3 -I plain_hebrew.py <work dir> <fleurs dir> ; joins ordinary Hebrew clips (FLEURS, CC-BY) into one file, so that training does not forget it
import sys,json,glob,os,subprocess
import numpy as np
work,fl=sys.argv[1:3]; ref={l.split('\t')[1]:l.split('\t')[2] for l in open(fl+'/dev.tsv')}
test={os.path.basename(f) for f in sorted(glob.glob(fl+'/w16/*.wav'))[:25]}
rows=[];parts=[];t=0
for f in sorted(glob.glob(fl+'/dev/*.wav')):
    b=os.path.basename(f)
    if b in test or b not in ref: continue
    if any(ref[b]==ref[x] for x in test if x in ref): continue      # same sentence, other reader
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16); d=len(a)/16000
    if d>28: continue
    rows.append({'s':round(t,2),'e':round(t+d,2),'t':ref[b].strip(),'score':100}); parts+=[a,np.zeros(8000,np.int16)]; t+=d+.5
    if t>1800: break
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','16000','-ac','1','-i','-','-b:a','96k',work+'/full/plain.mp3'],input=np.concatenate(parts).tobytes(),check=True)
json.dump(rows,open(work+'/fixed/plain.json','w'),ensure_ascii=False); print(len(rows),'clips %.1f min'%(t/60))
