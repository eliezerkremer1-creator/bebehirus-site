# Usage: python -I blend.py <base HF dir> <trained HF dir> <out dir> <share of the trained one, 0-1>
# Mixes the original with the trained model, so that ordinary Hebrew is not forgotten
import sys,torch
from transformers import WhisperForConditionalGeneration as W
b,t,o,a=sys.argv[1:5]; a=float(a); B=W.from_pretrained(b,dtype=torch.float32); X=W.from_pretrained(t,dtype=torch.float32).state_dict()
B.load_state_dict({k:v*(1-a)+X[k]*a for k,v in B.state_dict().items()}); B.half().save_pretrained(o)
