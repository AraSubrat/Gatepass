# record the common words whole. usage: recw.py shard of count
import sys,json,pickle,re,time
from beewords import LEX,OV
have=json.load(open('/home/user/Gatepass/phonics/snd/index.json'))['clips']
D=json.load(open('dic.json'))['words']; sh,of,N=map(int,sys.argv[1:4])
W=[(w,p) for w,p in D[:N] if 'w.'+w not in have][sh::of]
from core2 import *; from asr import asr,dd; from build_enc import rt
nz=lambda p: re.sub('[ˈˌː]','',p or '').replace('ᵻ','ɪ').replace('ə','ʌ').replace('ɐ','ʌ').replace('ɔ','ɑ').replace('ɒ','ɑ')
def same(w,p,h): h=re.sub('[^a-z]','',h.lower()); return h==w or nz(LEX.get(h))==nz(p)!='' 
out={}; t0=time.time(); todo=W
for r,(g,sp,pre) in enumerate([(4,.82,'jˈɛs, '),(2,.76,'ˈiːzi. '),(1,.84,'ðə '),(1,.7,'ˈiːzi. ')]):
  todo=[q for q in todo if q[0] not in out]
  for i in range(0,len(todo),g):
    q=todo[i:i+g]
    try: A=synl([p for _,p in q],voice='heart',pre=pre,sep='. — ',speed=sp)
    except KeyError as e: print('skip',q,e,flush=True); continue
    for (w,p),a in zip(q,A):
      x=cut(*a,rel=.012,maxpre=.12).astype(np.float32)
      if .2<len(x)/SR<1.3 and same(w,p,dd(asr(rt(x)))): out[w]=x
    if i//g%50==0: pickle.dump(out,open(f'rw_{sh}.pkl','wb')); print(r,i+g,'of',len(todo),'ok',len(out),f'{time.time()-t0:.0f}s',flush=True)
  pickle.dump(out,open(f'rw_{sh}.pkl','wb')); print('round',r,'ok',len(out),'of',len(W),f'{time.time()-t0:.0f}s',flush=True)
print('MISSED',' '.join(w for w,_ in W if w not in out)); print('END')
