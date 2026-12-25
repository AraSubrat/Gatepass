import pickle,json,glob,re; from build_enc import *
O='/home/user/Gatepass/phonics/snd/'; J=json.load(open(O+'index.json')); h=open(O+'../index.html').read()
W=[w.replace('-','') for w in re.search("const SPLIT7='(.*?)'",h)[1].split()]; A={}
for f in glob.glob('sev_[012].pkl'): A.update(pickle.load(open(f,'rb')))
N={'w.'+w:A[w] for w in W}
for f in('sev_b0.pkl','sev_b1.pkl','sev_x.pkl'): N.update(pickle.load(open(f,'rb')))
def enc(x): return subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -id3v2_version 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True,check=True).stdout
off=0; out=b''
for k in sorted(N): b=enc(N[k]); J['clips'][k]=['seven',off,len(b)]; off+=len(b); out+=b
open(O+'seven.mp3','wb').write(out); ps={}
for p,n in J['packs'].items():
  if p!='seven': ps[p]=n
  if p=='six': ps['seven']=off
J['packs']=ps; J['tricky']+=[w for w in 'giraffe penguin rainbow cupcake pancake snowman cheetah ladybug sparrow cabbage toaster curtain mailbox compass chimney volcano sweater glasses pretzel hamster lobster ostrich rooster trumpet printer scooter pumpkin'.split() if w not in J['tricky']]
json.dump(J,open(O+'index.json','w'),separators=(',',':')); print(off,len(N),len(J['clips']))
