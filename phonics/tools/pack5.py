import pickle,glob,json,subprocess,re,sys,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
from build_enc import rt; from asr import *; from five import W3
HOM.extend(set(q.split()) for q in 'whale wail|horse hoarse|bread bred|beach beech|wheel weal|plant planed|chair chare'.split('|'))
O='/home/user/Gatepass/phonics/snd/'; I=json.load(open(O+'index.json'))['clips']
W=re.search("const B5='(.*?)'",open(O+'../index.html').read())[1].split()
C={}
for f in sorted(glob.glob('five_*.pkl')):
  for p,(ks,r) in pickle.load(open(f,'rb')).items():
    for k in ks: C[k]=C.get(k,[])+list(r)
for k in C: C[k].sort(key=lambda q:q[0])
def old(k):
  p,o,n=I[k]; d=open(O+p+'.mp3','rb').read()[o:o+n]
  return np.frombuffer(subprocess.run('ffmpeg -v error -f mp3 -i - -f f32le -ar 24000 -ac 1 -'.split(),input=d,capture_output=True).stdout,'<f4')
def tries(x): return [dd(asr(y)) for y in(x,np.concatenate([np.zeros(6000),x*.6]))]
sh=int(sys.argv[1]); new={}
for w in W[sh::3]:
  k='w.'+w; r=[]
  if k in I and I[k][0]=='words': h=tries(old(k)); r.append((sum(same(w,q) for q in h)+.5,'old',h,None))
  for q in C.get(k,[])[:4]:
    if r and max(a[0] for a in r)>=1.9: break
    h=tries(rt(q[4])); r.append((sum(same(w,a) for a in h)-q[0]/100,'new',h,q[4]))
  r.sort(key=lambda a:-a[0]); b=r[0]; print(w,b[1],b[2],'' if b[0]>=1.8 else '  <<< '+str([a[2] for a in r[1:]]),flush=True)
  if b[3] is not None: new[k]=b[3]
  for n in(2,3,4):
    if W3[w][n-1]: new[f'h.{w}.{n}']=C[f'h.{w}.{n}'][0][4]
if sh==0:
  for k in('0.ai.','0.ow.','0.air.'): new[k]=C[k][0][4]
pickle.dump(new,open(f'five_new{sh}.pkl','wb'))
