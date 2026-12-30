# Usage: python -I train_decoder.py <work dir> <HF model dir> <out dir> [epochs] [lr]
# Trains only the writing half (decoder). The listening half (encoder) stays as it is, so its output is computed once and kept.
import json,glob,os,sys,subprocess,random,time,math
import numpy as np,torch
from transformers import WhisperForConditionalGeneration,WhisperProcessor
from transformers.modeling_outputs import BaseModelOutput
work,mdl,out=sys.argv[1:4]; EP=float(sys.argv[4]) if len(sys.argv)>4 else 4; LR=float(sys.argv[5]) if len(sys.argv)>5 else 1e-5
torch.set_num_threads(4); random.seed(1); torch.manual_seed(1); os.chdir(work); os.makedirs('enc',exist_ok=True)
P=WhisperProcessor.from_pretrained(mdl); M=WhisperForConditionalGeneration.from_pretrained(mdl,dtype=torch.float32)
items=[]
for f in sorted(glob.glob('fixed/*.json')):
    i=os.path.basename(f)[:-5]; rows=[(k,r) for k,r in enumerate(json.load(open(f))) if r['score']>=78 and 2<r['e']-r['s']<29.5]
    need=[(k,r) for k,r in rows if not os.path.exists('enc/%s_%d_%d.npy'%(i,int(r['s']*100),int(r['e']*100)))]
    if need: a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','full/%s.mp3'%i,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    for k,r in rows:
        n='enc/%s_%d_%d.npy'%(i,int(r['s']*100),int(r['e']*100))
        if not os.path.exists(n):
            x=P.feature_extractor(a[max(0,int((r['s']-.15)*16000)):int((r['e']+.2)*16000)],sampling_rate=16000,return_tensors='pt').input_features
            with torch.inference_mode(): h=M.model.encoder(x).last_hidden_state[0].numpy().astype(np.float16)
            np.save(n+'.tmp.npy',h); os.rename(n+'.tmp.npy',n)
        items.append((n,r['t'],r['e']-r['s']))
    if i in ('177237','176328','174425','172818','169755'): random.Random(int(i)).shuffle(rows); cut=[('enc/%s_%d_%d.npy'%(i,int(r['s']*100),int(r['e']*100))) for _,r in rows[len(rows)//2:]]; items=[x for x in items if x[0] not in cut]   # only half of the sung reading, so that speech leads
    print('ready',i,len(rows),time.strftime('%H:%M'),flush=True)
if EP==0: sys.exit()
P.tokenizer.set_prefix_tokens(language='he',task='transcribe',predict_timestamps=False)
lab=[P.tokenizer(t).input_ids for _,t,_ in items]; keep=[j for j,l in enumerate(lab) if len(l)<440]
print('pieces',len(keep),'minutes %.0f'%(sum(items[j][2] for j in keep)/60),flush=True)
M.model.encoder=None; dec=M.model.decoder
for p in M.parameters(): p.requires_grad=False
for l in dec.layers:
    for p in l.parameters(): p.requires_grad=True
for p in dec.layer_norm.parameters(): p.requires_grad=True
par=[p for p in M.parameters() if p.requires_grad]; opt=torch.optim.AdamW(par,lr=LR,weight_decay=.01)
BS=4; steps=int(EP*(len(keep)//BS)); s=0; M.train(); t0=time.time(); run=0
while s<steps:
    random.shuffle(keep)
    for b in range(0,len(keep)-BS+1,BS):
        if s>=steps: break
        js=keep[b:b+BS]; L=max(len(lab[j]) for j in js); ids=torch.full((BS,L),P.tokenizer.pad_token_id); y=torch.full((BS,L),-100)
        for q,j in enumerate(js): v=torch.tensor(lab[j]); ids[q,:len(v)]=v; y[q,:len(v)]=v
        y[:,:3]=-100                                                    # the prompt itself is not learned
        h=torch.from_numpy(np.stack([np.load(items[j][0]) for j in js]).astype(np.float32))
        o=dec(input_ids=ids[:,:-1],encoder_hidden_states=h).last_hidden_state; g=M.proj_out(o)
        loss=torch.nn.functional.cross_entropy(g.reshape(-1,g.shape[-1]),y[:,1:].reshape(-1),ignore_index=-100)
        loss.backward(); torch.nn.utils.clip_grad_norm_(par,1.0)
        for z in opt.param_groups: z['lr']=LR*min(1,(s+1)/20)*max(.05,1-s/steps)
        opt.step(); opt.zero_grad(); s+=1; run+=loss.item()
        if s%10==0: print('step %d/%d loss %.3f  %.1f min'%(s,steps,run/10,(time.time()-t0)/60),flush=True); run=0
F=WhisperForConditionalGeneration.from_pretrained(mdl,dtype=torch.float32); F.model.decoder.load_state_dict(dec.state_dict())
F.half().save_pretrained(out); P.save_pretrained(out); print('SAVED')
