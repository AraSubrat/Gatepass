import pickle,json,subprocess,numpy as np
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); C=J['clips']
A={k:v[3] for k,v in pickle.load(open('hiss.pkl','rb')).items()}
for v in 'aou': A.update(pickle.load(open(f'vow_{v}.pkl','rb')))
A={k:x*min(1.8,.95/abs(x).max(),.16/np.sqrt(np.mean(np.sort(x**2)[-len(x)//2:]))) for k,x in A.items()}
off=0; out=b''
for k in sorted(A):
  x=np.concatenate([A[k],np.zeros(720)]).astype('<f4').tobytes(); b=subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=x,capture_output=True,check=True).stdout
  C[k]=['fix',off,len(b)]; off+=len(b); out+=b
open(O+'fix.mp3','wb').write(out); J['packs']['fix']=off; json.dump(J,open(O+'index.json','w'),separators=(',',':')); print('fixed',len(A),off)
