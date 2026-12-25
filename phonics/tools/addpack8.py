import pickle,json; from build_enc import *; from beewords import B1,B2
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); A={}
for i in(0,1): A.update({k:v[3] for k,v in pickle.load(open(f'bee_{i}.pkl','rb')).items()}); A.update(pickle.load(open(f'names_{i}.pkl','rb')))
try: A.update(pickle.load(open('bee_x.pkl','rb')))
except FileNotFoundError: pass
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
two={w for w,_,_ in B2}; new={}
for p,want in(('bee',lambda k:k.split('.')[1] not in two),('champ',lambda k:k.split('.')[1] in two)):
  off=0; out=b''
  for k in sorted(A):
    if want(k): b=enc(A[k]); J['clips'][k]=[p,off,len(b)]; off+=len(b); out+=b
  open(O+p+'.mp3','wb').write(out); new[p]=off
J['packs']={**{p:n for p,n in J['packs'].items() if p not in new},**new}      # last to load: these levels come last
J['tricky']+=[w for w,_,_ in B1+B2 if w not in J['tricky']]
json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(new,len(A),len(J['clips']))
