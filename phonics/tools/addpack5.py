import pickle,json,glob; from build_enc import *
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); N={}
for f in sorted(glob.glob('five_new?.pkl')): N.update(pickle.load(open(f,'rb')))
g=lambda n:pickle.load(open(f'fy_{n}.pkl','rb')); N['w.whale']=g('whale'); N['w.wheel']=g('wheel'); N['h.snake.3']=N['h.snail.3']=g('sna')[4]; N['h.spoon.4']=g('spoo')[4]
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
off=0; out=b''
for k in sorted(N): b=enc(N[k]); J['clips'][k]=['five',off,len(b)]; off+=len(b); out+=b
open(O+'five.mp3','wb').write(out); ps={}
for p,n in J['packs'].items():
  if p!='five': ps[p]=n
  if p=='four': ps['five']=off
J['packs']=ps; J['tricky']+=[w for w in 'snake grape skate globe stone whale house mouse cloud crown bread chair horse'.split() if w not in J['tricky']]
json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(off,len(N),len(J['clips']))
