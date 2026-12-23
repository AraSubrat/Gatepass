import pickle,glob,json,subprocess,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
O='/home/user/Gatepass/phonics/snd/'; SR=24000
for f in glob.glob(O+'*'): os.remove(f)
TR='the this that then them with he she me we be go no so to do you my by fly sky cry cow now how wow bow boy toy joy day say may way play was are one two all ball call tall wall of as is his has put pull push book look cook good foot cake make name game bike like five nine home nose love baby mummy daddy happy snail rain train tail boat goat coat sea tea eat pie eye girl water apple hello bear hair snow blue'.split()
P={}
w={}
for f in('words0.pkl','words1.pkl'): w.update(pickle.load(open(f,'rb')))
for n in('jet','nut','bin','wall','tin','hen','fan','hut'):
  if os.path.exists(f'hard_{n}.pkl'): w[n]=pickle.load(open(f'hard_{n}.pkl','rb'))
P['words']={'w.'+k:v for k,v in w.items()}|pickle.load(open('singles.pkl','rb'))
RT={}
for f in glob.glob('retry_*.pkl'): RT.update(pickle.load(open(f,'rb')))
CV={}
for f in glob.glob('cv_*.pkl'): CV.update(pickle.load(open(f,'rb')))
S=[]
for f in glob.glob('bank/*.pkl'):
  d={}
  for k,v in pickle.load(open(f,'rb')).items():
    r=RT.get((f,k)); v=r if r and r[0]<v[0] else v; k=k if k[0]!='.' else '0'+k
    if k in CV and CV[k][0]<v[0]: v=CV[k]
    d[k]=v[2]; S.append(v[0])
  P[os.path.basename(f)[:-4]]=d
S=np.array(S); print(len(S),'syllables; median score',np.median(S).round(1),'weak(>13)',int((S>13).sum()),'retried',len(RT))
def enc(x):
  return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-c:a','libmp3lame','-b:a','40k','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
idx={'packs':{},'clips':{},'tricky':TR}
order=['words']+[p for p in '0 k b d f g h j l m n p r s t v w y z sh ch th qu'.split() if p in P]
for p in order:
  ks=list(P[p]); bs=list(ThreadPoolExecutor(3).map(enc,[P[p][k] for k in ks])); off=0
  for k,b in zip(ks,bs): idx['clips'][k]=[p,off,len(b)]; off+=len(b)
  open(O+p+'.mp3','wb').write(b''.join(bs)); idx['packs'][p]=off
json.dump(idx,open(O+'index.json','w'),separators=(',',':')); print(len(idx['clips']),sum(idx['packs'].values())/1e6,'MB',idx['packs'])
