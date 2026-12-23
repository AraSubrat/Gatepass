import json,glob,numpy as np,onnxruntime as ort
B='/tmp/claude-0/s/794459754405/scratchpad/'
M=json.load(open(glob.glob(B+'voices/en_GB*/*/*.json')[0]))['phoneme_id_map']; SR=22050
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.inter_op_num_threads=1
S=ort.InferenceSession(B+'cori.onnx',o)
def synl(items,pre='lˈɪsən. ',sep='. ',ls=1.25,ns=.35,nw=.3):
  "speak several items as short sentences; return [(wave,a,b)] from the model's own durations"
  ids=[1,0];sp=[]
  def add(s):
    for c in s: ids.extend([M[c][0],0])
  add(pre)
  for it in items: a=len(ids); add(it); sp.append((a,len(ids))); add(sep)
  ids.append(2)
  w,d=S.run(None,{'input':np.array([ids]),'input_lengths':np.array([len(ids)]),'scales':np.array([ns,ls,nw],np.float32)})
  w=w.squeeze(); d=np.cumsum(np.concatenate([[0],d.squeeze()]))*256
  return [(w,int(d[a]),int(d[b])) for a,b in sp]
def cut(w,a,b,pre=.05,post=.12):
  s0=max(0,a-int(pre*SR)); e0=min(len(w),b+int(post*SR)); x=w[s0:e0].copy()
  n=110; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x)-n,n)]); m=e.max()
  k=np.where(e>max(.02*m,.0006))[0]
  s=max(0,k[0]*n-int(.008*SR)); t=min(len(x),k[-1]*n+n+int(.02*SR)); x=x[s:t]
  f=int(.004*SR); x[:f]*=np.linspace(0,1,f); g=min(len(x),int(.03*SR)); x[-g:]*=np.linspace(1,0,g)
  r=np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:])); x=x*(.16/r); p=abs(x).max()
  return x*min(1,.95/p)
def formants(x):
  "median F1,F2 over the loudest half, LPC at 11 kHz"
  from scipy.signal import resample_poly
  y=resample_poly(x,1,2); fs=SR/2; y=np.append(y[0],y[1:]-.97*y[:-1]); N=int(.03*fs); fr=[y[i:i+N] for i in range(0,len(y)-N,N//2)]
  E=np.array([np.sum(f**2) for f in fr]); r=[]
  for f in [fr[i] for i in np.argsort(-E)[:max(3,len(fr)//2)]]:
    f=f*np.hamming(N); ac=np.correlate(f,f,'full')[N-1:N+12]
    from scipy.linalg import toeplitz
    a=np.linalg.solve(toeplitz(ac[:12])+np.eye(12)*ac[0]*1e-6,ac[1:13]); z=np.roots(np.r_[1,-a]); z=z[z.imag>0.01]
    fq=np.sort([np.angle(c)*fs/2/np.pi for c in z if -np.log(abs(c))*fs/np.pi<500 and 250<np.angle(c)*fs/2/np.pi<4000])
    if len(fq)>1: r.append(fq[:2])
  return np.median(r,0).round().astype(int).tolist() if r else [0,0]
