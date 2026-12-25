import pickle,json,glob; from build_enc import *; from concurrent.futures import ThreadPoolExecutor as TP
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); C=J['clips']
def drop(pk):
  for k in [k for k,v in C.items() if v[0] in pk]: del C[k]
  for p in pk: J['packs'].pop(p,0)
drop([p for p in list(J['packs']) if p.startswith('dic') or p=='join'])
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
def put(pk,A):
  ks=sorted(A); off=0; out=b''
  with TP(4) as t: E=list(t.map(lambda k:enc(A[k]),ks))
  for k,b in zip(ks,E): C[k]=[pk,off,len(b)]; off+=len(b); out+=b
  open(O+pk+'.mp3','wb').write(out); J['packs'][pk]=off; print(pk,len(A),off)
U={}
for f in glob.glob('un_*.pkl'): U.update({k:b[3] for k,b in pickle.load(open(f,'rb')).items()})
put('join',{k:x for k,x in U.items() if k not in C})
W={}
for f in glob.glob('rw_*.pkl'): W.update(pickle.load(open(f,'rb')))
W={'w.'+w:x for w,x in W.items() if 'w.'+w not in C}; ks=sorted(W)
for i in range(0,len(ks),250): put(f'dic{i//250}',{k:W[k] for k in ks[i:i+250]})
J['say']=json.load(open('say.json'))
json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(len(C),'clips')
