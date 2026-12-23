import json,numpy as np,onnxruntime as ort,os
import core; from core import formants
B='/tmp/claude-0/s/794459754405/scratchpad/'; K=B+'kk/kokoro-multi-lang-v1_0/'
SR=core.SR=24000
if not os.path.exists(B+'kok.onnx'):
  import onnx; m=onnx.load(K+'model.onnx'); m.graph.output.append(onnx.helper.make_tensor_value_info('/Clip_output_0',onnx.TensorProto.FLOAT,None)); onnx.save(m,B+'kok.onnx')
M={}
for l in open(K+'tokens.txt',encoding='utf8'):
  l=l.rstrip('\n'); c,i=l.rsplit(' ',1); M[c if c else ' ']=int(i)
V=np.fromfile(K+'voices.bin',np.float32).reshape(-1,510,1,256)
ID=dict(heart=3,bella=2,nicole=6,alice=20,emma=21,isabella=22,lily=23,alpha=31)
o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get('TH','1')); o.inter_op_num_threads=1
S=ort.InferenceSession(B+'kok.onnx',o)
def fix(s): return s.replace('dʒ','ʤ').replace('tʃ','ʧ')
def synl(items,voice='emma',pre='ˈiːzi. ',sep='. ',speed=.85,**k):
  ids=[0];sp=[]
  def add(s): ids.extend(M[c] for c in fix(s))
  add(pre)
  for it in items: a=len(ids); add(it); sp.append((a,len(ids))); add(sep)
  if ids[-1]==M[' ']: ids.pop()
  ids.append(0)
  st=sum(w*V[ID[v]] for v,w in (voice.items() if isinstance(voice,dict) else [(voice,1)]))[len(ids)-2]
  r=S.run(['audio','/Clip_output_0'],{'tokens':np.array([ids]),'style':st.astype(np.float32),'speed':np.array([speed],np.float32)})
  w=r[0].squeeze(); d=np.concatenate([[0],np.cumsum(r[1].squeeze())]); h=len(w)/d[-1]
  return [(w,int(d[a]*h),int(d[b]*h)) for a,b in sp]
from core import cut
def cut(w,a,b,maxpost=.16,maxpre=.2,rel=.02):
  "trim to the item: walk outward from its own token span to the first silence, never into a neighbour"
  n=120; nf=len(w)//n; e=np.sqrt(np.mean(w[:nf*n].reshape(nf,n)**2,1)); A,B2=a//n,min(nf-1,b//n); m=e[A:B2+1].max(); th=max(rel*m,.0008)
  q=e<th
  # end: after the span, stop at first 25ms quiet run; if none, the quietest frame in the window
  hi=min(nf-1,B2+int(maxpost*SR/n)); E=None
  if q[max(A,B2-4):B2+1].all():
    E=B2
    while E>A and q[E]: E-=1
    E+=2
  else:
    for i in range(B2,hi-5):
      if q[i:i+5].all(): E=i+1; break
    if E is None: E=B2+int(np.argmin(e[B2:hi+1]))
  lo=max(0,A-int(maxpre*SR/n)); s=None
  if q[A]:
    s=A
    while s<E and q[s]: s+=1
    s=max(s-2,0)
  else:
    for i in range(A,lo,-1):
      if q[i]: s=i-1; break
    if s is None: s=lo+int(np.argmin(e[lo:A+1]))
  x=w[max(0,s*n):min(len(w),E*n+n)].copy()
  f=int(.004*SR); x[:f]*=np.linspace(0,1,f); g=min(len(x),int(.025*SR)); x[-g:]*=np.linspace(1,0,g)
  r=np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:])); x=x*(.16/r); p=abs(x).max()
  return x*min(1,.95/p)
