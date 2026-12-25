# join "vi" and "ind" inside the shared vowel. The same steps run in the page (index.html, join())
import re,json,subprocess,numpy as np
O='/home/user/Gatepass/phonics/snd/'; SR=24000
C=json.load(open(O+'index.json'))['clips']; _p={}
def clip(k,C=C):
  p,o,n=C[k]
  if p not in _p: _p[p]=open(O+p+'.mp3','rb').read()
  x=np.frombuffer(subprocess.run('ffmpeg -v error -f mp3 -i - -f f32le -ar 24000 -ac 1 -'.split(),input=_p[p][o:o+n],capture_output=True).stdout,np.float32)
  a=np.where(abs(x)>.004)[0]; return x[max(0,a[0]-140):a[-1]+140]
def env(x,n=240): m=len(x)//n; return np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)+1e-12)
def join(a,b,keep=.09,skip=.05,fade=.03):
  """a: onset+vowel, fading out. b: vowel+ending. Leave a while its vowel is still strong, enter b just after its start"""
  ea=env(a); pk=int(np.argmax(ea)); first=int(np.where(ea>.5*ea.max())[0][0])       # vowel of a: from 'first'
  ta=min(first*240+int(keep*SR),len(a)-int((fade+.02)*SR))
  eb=env(b); fb=int(np.where(eb>.4*eb.max())[0][0])*240; tb=fb+int(skip*SR); n=int(fade*SR)
  w=a[ta:ta+n]; best,bs=0,-9
  for s in range(0,int(.012*SR),2):                      # line up the two voices' waves
    v=b[tb+s:tb+s+n]
    if len(v)<n: break
    q=float((w*v).sum()/np.sqrt((w*w).sum()*(v*v).sum()+1e-9))
    if q>bs: bs,best=q,s
  tb+=best; v=b[tb:tb+n]; g=np.clip(np.sqrt((w*w).mean()/((v*v).mean()+1e-9)),.6,1.6)
  r=np.linspace(0,1,n); tail=b[tb:].copy(); ramp=np.ones(len(tail)); m=min(len(tail),int(.12*SR)); ramp[:m]=np.linspace(g,1,m); tail*=ramp
  return np.concatenate([a[:ta],w*(1-r)+tail[:n]*r,tail[n:]]).astype(np.float32),bs
