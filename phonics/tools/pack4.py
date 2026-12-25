import pickle,glob,json,subprocess,re,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
from build_enc import rt; from asr import *
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); I=J['clips']
W=re.search("const B4='(.*?)'",open(O+'../index.html').read())[1].split(); print(len(W))
C={}
for f in sorted(glob.glob('lv2_?3.pkl'))+sorted(glob.glob('lv3_?.pkl')):
  for p,(ks,r) in pickle.load(open(f,'rb')).items():
    for k in ks: C[k]=C.get(k,[])+list(r)
for k in C: C[k].sort(key=lambda q:q[0])
def old(k):
  p,o,n=I[k]; d=open(O+p+'.mp3','rb').read()[o:o+n]
  return np.frombuffer(subprocess.run('ffmpeg -v error -f mp3 -i - -f f32le -ar 24000 -ac 1 -'.split(),input=d,capture_output=True).stdout,'<f4')
HOM.extend([{'plug','plugged'},{'sink','sync'},{'ring','wring'},{'doll','dal'}]) if False else None
def tries(x): return [dd(asr(y)) for y in(x,np.concatenate([np.zeros(6000),x*.6]))]
new={}
def judge(w):
  k='w.'+w; r=[]
  if k in I: h=tries(old(k)); r.append((sum(same(w,q) for q in h)+.5,'old',h,None))
  for q in C.get(k,[])[:4]:
    if r and max(a[0] for a in r)>=2: break
    h=tries(rt(q[4])); r.append((sum(same(w,a) for a in h)-q[0]/100,'new',h,q[4]))
  r.sort(key=lambda a:-a[0]); return w,r
for w,r in map(judge,W):
  b=r[0]; print(w,b[1],b[2],'' if b[0]>=1.8 else '  <<< '+str([a[2] for a in r[1:]]),flush=True)
  if b[3] is not None: new['w.'+w]=b[3]
for w in 'frog flag crab drum plug tree star'.split():
  for n in(2,3): new[f'h.{w}.{n}']=C[f'h.{w}.{n}'][0][4]
for w in('boat','goat','book'): new[f'h.{w}.3']=C[f'h.{w}.3'][0][4]
for k in('0.oa.','0.uu.'): new[k]=C[k][0][4]
new['p.level']=next(v for k,v in C.items() if k=='p.level')[0][4]; print('phrase:',asr(rt(new['p.level'])))
pickle.dump(new,open('lv4_new.pkl','wb')); print(len(new),sorted(new))
