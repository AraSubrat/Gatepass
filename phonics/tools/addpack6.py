import pickle,json,glob,re; from build_enc import *
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); h=open(O+'../index.html').read()
W=[w.replace('-','') for w in re.search("const SPLIT='(.*?)'",h)[1].split()]; A={}
for f in glob.glob('six_[012].pkl'): A.update(pickle.load(open(f,'rb')))
for w in('pillow','puppet'): A[w]=pickle.load(open(f'sr_{w}.pkl','rb'))
N={'w.'+w:A[w] for w in W}; N.update(pickle.load(open('six_b.pkl','rb')))
x=N['k.uu.k']; n=240; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x)-n,n)]); p=int(np.argmax(e)); q=np.where(e[p:]<.15*e.max())[0][0]; y=x[:(p+q)*n].copy(); y[-1200:]*=np.linspace(1,0,1200); N['k.uu.']=y; print('coo',len(y)/24000)
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
off=0; out=b''
for k in sorted(N): b=enc(N[k]); J['clips'][k]=['six',off,len(b)]; off+=len(b); out+=b
open(O+'six.mp3','wb').write(out); ps={}
for p,n in J['packs'].items():
  if p!='six': ps[p]=n
  if p=='five': ps['six']=off
J['packs']=ps; J['tricky']+=[w for w in 'spider carrot parrot candle monkey donkey turkey pencil turtle bottle flower window pillow cookie lizard mirror walnut wallet'.split() if w not in J['tricky']]
json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(off,len(N),len(J['clips']))
