import pickle,json,glob; from build_enc import *; from blends import W
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); A={}
for f in sorted(glob.glob('bl_[0-9].pkl'))+sorted(glob.glob('bl_x*.pkl')): A.update({k:v for k,v in pickle.load(open(f,'rb')).items() if v[0]==2 or k not in A})
bad=[w for w in A if A[w][0]<2]; print('left out:',bad)
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
off=0; out=b''
for w in sorted(A):
  if w in bad: continue
  b=enc(A[w][2]); J['clips']['w.'+w]=['blend',off,len(b)]; off+=len(b); out+=b
open(O+'blend.mp3','wb').write(out); J['packs'].pop('blend',0); J['packs']['blend']=off
json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(len(A)-len(bad),off,len(J['clips']))
