import onnxruntime as o,numpy as np,json,wave,sys,glob,os
base=sys.argv[1]; V={v:k for k,v in json.load(open(sys.argv[2]+'/vocab.json')).items()}
so=o.SessionOptions(); so.intra_op_num_threads=4
s=o.InferenceSession(sys.argv[2]+'/m.onnx',so); inp=s.get_inputs()[0].name
idx={q[0]:q[1] for q in json.load(open(base+'/index.json'))}; out={}
for f in sorted(glob.glob(base+'/*.wav')):
    i=int(os.path.basename(f)[:-4]); w=wave.open(f); a=np.frombuffer(w.readframes(16000*40),np.int16).astype(np.float32)/32768
    txt=''
    for c in range(0,len(a),160000):
        x=a[c:c+160000]
        if len(x)<8000: continue
        x=(x-x.mean())/(x.std()+1e-7); r=s.run(None,{inp:x[None]})[0][0].argmax(-1); p=-1
        for t in r:
            if t!=p and not V[t].startswith('<'): txt+=V[t]
            p=t
        txt+=' / '
    out[i]=txt; n=max(1,len(txt)); print(i,idx[i],'| s%.3f t%.3f o%.3f a%.3f'%tuple(sum(txt.count(ch) for ch in g)/n for g in ('s','t','oɔ','aɑæ')),'\n  ',txt[:330],flush=True)
json.dump(out,open(base+'/phon.json','w'),ensure_ascii=False)
