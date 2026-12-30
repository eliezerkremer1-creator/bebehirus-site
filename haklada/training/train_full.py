# Full training on a graphics card (Colab T4): both the listening and the writing halves, through small added layers (LoRA).
# Usage: python train_full.py <folder with data.json> <out folder> [epochs] [max steps, for a dry run] [model]
import json,os,re,sys,random,subprocess,time
import numpy as np,torch
from transformers import WhisperForConditionalGeneration,WhisperProcessor
import transformers,warnings; transformers.logging.set_verbosity_error(); warnings.filterwarnings('ignore')
from peft import LoraConfig,get_peft_model
data,out=sys.argv[1:3]; EP=int(sys.argv[3]) if len(sys.argv)>3 else 8; MAX=int(sys.argv[4]) if len(sys.argv)>4 else 0
MDL=sys.argv[5] if len(sys.argv)>5 else 'ivrit-ai/whisper-large-v3-turbo'
dev='cuda' if torch.cuda.is_available() else 'cpu'
if dev=='cpu' and not MAX: sys.exit('אין כרטיס GPU. בתפריט Runtime -> Change runtime type בחר T4 GPU והפעל שוב.')
random.seed(1); torch.manual_seed(1); D=json.load(open(data+'/data.json'))
P=WhisperProcessor.from_pretrained(MDL); P.tokenizer.set_prefix_tokens(language='he',task='transcribe',predict_timestamps=False)
M=WhisperForConditionalGeneration.from_pretrained(MDL,dtype=torch.float32)
def au(f,sp=1.0):
    c=['ffmpeg','-loglevel','error','-i',data+'/'+f]+(['-af','atempo=%.3f'%sp] if sp!=1 else [])+['-ar','16000','-ac','1','-f','s16le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
feat=lambda xs:P.feature_extractor(xs,sampling_rate=16000,return_tensors='pt').input_features
nz=lambda s:re.sub(r'[^א-ת0-9a-z ]','',re.sub('[-־]',' ',s.lower())).split()
def errs(r,h,free):
    r,h=nz(r),nz(h); d=list(range(len(h)+1))
    for i,a in enumerate(r,1):
        p,d[0]=d[0],i
        for j,b in enumerate(h,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(a!=b))
    return (min(d) if free else d[-1]),len(r)
# a few corrected pieces are kept aside to choose the best round; the test itself is only used before and after
random.shuffle(D['train']); sp=[x for x in D['train'] if x['k']=='speech'][:24]; D['train']=[x for x in D['train'] if x not in sp]; VAL=[{**x,'f':[x['f']]} for x in sp]
def test(m,name,n=None,S=None):
    m.eval(); m.config.use_cache=True; E={}
    for x in (S or D['test'])[:n]:
        X=feat([au(f) for f in x['f']]).to(dev)
        with torch.no_grad(),torch.autocast(dev,dtype=torch.float16 if dev=='cuda' else torch.bfloat16):
            g=m.generate(input_features=X,language='he',task='transcribe',max_new_tokens=400)
        h=' '.join(P.batch_decode(g,skip_special_tokens=True)); e,n_=errs(x['t'],h,x['k']=='shiurim'); a=E.setdefault(x['k'],[0,0]); a[0]+=e; a[1]+=n_
        if x['k']=='shiurim': print('   ',h[:160])
    r={k:round(100*a/b,1) for k,(a,b) in E.items()}; m.config.use_cache=False; print('***',name,'אחוז טעויות:',r,flush=True); return r
M.to(dev); res={'before':test(M,'לפני האימון',2 if MAX else None)}
M.config.apply_spec_augment=True; M.config.mask_time_prob=.05; M.config.mask_feature_prob=.05; M.config.mask_feature_length=10
M.model.encoder.conv1.register_forward_hook(lambda m,i,o:o.requires_grad_(True) if M.training else o)
M.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False}); M.config.use_cache=False
L=get_peft_model(M,LoraConfig(r=16,lora_alpha=32,lora_dropout=.05,target_modules=['q_proj','v_proj','fc1','fc2'])); L.print_trainable_parameters()
par=[p for p in L.parameters() if p.requires_grad]; LR=1e-4; opt=torch.optim.AdamW(par,lr=LR,weight_decay=.01)
sc=torch.amp.GradScaler(dev,enabled=dev=='cuda'); T=[x for x in D['train'] if len(P.tokenizer(x['t']).input_ids)<440]; BS=8 if not MAX else 2
steps=MAX or EP*(len(T)//BS); s=0; t0=time.time(); run=0; best=None; os.makedirs(out,exist_ok=True)
while s<steps:
    random.shuffle(T)
    for b in range(0,len(T)-BS+1,BS):
        if s>=steps: break
        L.train(); B=T[b:b+BS]; x=feat([au(q['f'],random.choice([.9,1,1,1.1])) for q in B]).to(dev)
        lab=[P.tokenizer(q['t']).input_ids for q in B]; n=max(map(len,lab)); ids=torch.full((BS,n),P.tokenizer.pad_token_id); y=torch.full((BS,n),-100)
        for k,v in enumerate(lab): ids[k,:len(v)]=torch.tensor(v); y[k,:len(v)]=torch.tensor(v)
        y[:,:3]=-100
        with torch.autocast(dev,dtype=torch.float16 if dev=='cuda' else torch.bfloat16):
            o=L(input_features=x,decoder_input_ids=ids[:,:-1].to(dev)).logits
        loss=torch.nn.functional.cross_entropy(o.float().reshape(-1,o.shape[-1]),y[:,1:].reshape(-1).to(dev),ignore_index=-100)
        sc.scale(loss).backward(); sc.unscale_(opt); torch.nn.utils.clip_grad_norm_(par,1.0)
        for z in opt.param_groups: z['lr']=LR*min(1,(s+1)/30)*max(.05,1-s/steps)
        sc.step(opt); sc.update(); opt.zero_grad(); s+=1; run+=loss.item()
        if s%20==0: print('שלב %d מתוך %d, %.0f דקות, loss %.3f'%(s,steps,(time.time()-t0)/60,run/20),flush=True); run=0
    e=s//max(1,len(T)//BS)
    if True:
        r=test(L,'אחרי %d סיבובים'%e,2 if MAX else None,VAL); res['epoch%d'%e]=r; v=r['speech']
        if best is None or v<best:
            best=v; L.save_pretrained(out)
            from safetensors.torch import load_file,save_file
            f=out+'/adapter_model.safetensors'; save_file({k:w.half() for k,w in load_file(f).items()},f)
        json.dump(res,open(out+'/results.json','w'),ensure_ascii=False)
from peft import set_peft_model_state_dict
set_peft_model_state_dict(L,{k:w.float() for k,w in load_file(out+'/adapter_model.safetensors').items()}); res['after']=test(L,'בסוף האימון',2 if MAX else None)
json.dump(res,open(out+'/results.json','w'),ensure_ascii=False); print('הסתיים. לפני:',res['before'],' אחרי:',res['after'])
