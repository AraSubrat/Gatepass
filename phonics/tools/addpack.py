import pickle,json; from build_enc import *
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); N=pickle.load(open('lv4_new.pkl','rb'))
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
off=0; out=b''
for k in sorted(N): b=enc(N[k]); J['clips'][k]=['four',off,len(b)]; off+=len(b); out+=b
open(O+'four.mp3','wb').write(out); ps={}
for p,n in J['packs'].items():
  if p!='four': ps[p]=n
  if p=='words': ps['four']=off
J['packs']=ps; json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(off,len(J['clips']))
