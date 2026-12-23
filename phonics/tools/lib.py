import json,glob,numpy as np,onnxruntime as ort,torch,warnings,scipy.signal as sg
warnings.filterwarnings('ignore'); torch.set_num_threads(1)
B='/tmp/claude-0/s/794459754405/scratchpad/'
from allosaurus.app import read_recognizer
R=read_recognizer('eng2102')
from allosaurus.audio import Audio
VOC=[l.split() for l in open(glob.glob(B+'mm/r/envs/t/lib/python3.11/site-packages/allosaurus/pretrained/eng2102/phone.txt')[0])]
IDX={p:int(i) for p,i in VOC}; INV={v:k for k,v in IDX.items()}
def lp(x):
  y=np.concatenate([np.zeros(4400),x,np.zeros(4400)]); y=sg.resample_poly(y,2,3)
  a=Audio(); a.samples=(y*32767).astype(np.int16); a.sample_rate=16000; a.sample_size=len(y); a.channel_number=1
  f=R.pm.compute(a)[None]
  with torch.no_grad(): return torch.log_softmax(R.am(torch.tensor(f,dtype=torch.float32),torch.tensor([f.shape[1]],dtype=torch.int32)),-1)[0]
def greedy(l):
  r=[];p=0
  for i in l.argmax(-1).tolist():
    if i!=p and i: r.append(INV.get(i,'?'))
    p=i
  return ''.join(r)
AL={'ə':['ə','ʌ'],'ʌ':['ʌ','ə','ɑ'],'a':['æ'],'ɛ':['ɛ'],'ɪ':['ɪ'],'ɒ':['ɑ','ɔ'],'iː':['i'],'uː':['u'],'ɑː':['ɑ'],'j':['j'],'dʒ':['d͡ʒ'],'tʃ':['t͡ʃ']}
import itertools
def score(l,units):
  best=1e9
  for c in itertools.product(*[AL.get(u,[u]) for u in units]):
    t=torch.tensor([[IDX[p] for p in c]]); v=torch.nn.functional.ctc_loss(l[:,None],t,torch.tensor([l.shape[0]]),torch.tensor([len(c)]),blank=0,reduction='sum').item(); best=min(best,v)
  return best
