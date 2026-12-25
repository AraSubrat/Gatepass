# words, meanings and sentences for the spelling bee; every take is written down by the speech checker and compared. usage: bee.py shard of
import sys,pickle,os; from core2 import *; from asr import asr,same,dd; from build_enc import rt; from beewords import *
HO=[set(q.split()) for q in 'grey gray|colours colors|mum mom|night knight|eight 8 ate|seven 7|two 2 to|one 1|weather whether|its it|there their|dad dead|please pleas'.split('|')]
def eq(a,b): return a==b or any(a in s and b in s for s in HO)
def err(a,b):
  d=list(range(len(b)+1))
  for i,x in enumerate(a,1):
    p,d[0]=d[0],i
    for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(not eq(x,y)))
  return d[-1]
def jobs():
  J=json.load(open('/home/user/Gatepass/phonics/snd/index.json'))['clips']
  for w,m,s in B1+B2:
    yield 'w.'+w,w
    yield 'm.'+w,m
    yield 's.'+w,s
def take(k,t,n):
  p=g2p(t)
  if k[0]=='w':
    pre,sp=(('ˈiːzi. ',.78),('ðə blˈu ',.8),('ɐ sˈɔft ',.72),('jˈɛs, ',.88))[n]; x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.02,maxpre=.12)
  else:
    pre,sp=(('',.86),('',.8),('ˈiːzi. ',.86),('',.92))[n]; w,a,b=synl([p],voice='heart',pre=pre,sep=' ',speed=sp)[0]; x=cut(w,a,b,rel=.012,maxpost=.5)
  return x.astype(np.float32)
if __name__=='__main__':
  sh,of=int(sys.argv[1]),int(sys.argv[2]); f=f'bee_{sh}.pkl'; out=pickle.load(open(f,'rb')) if os.path.exists(f) else {}
  for i,(k,t) in enumerate(jobs()):
    if i%of!=sh or k in out: continue
    r=[]
    for n in range(4):
      x=take(k,t,n); y=rt(x); h=dd(asr(y)) if k[0]=='w' else asr(y); e=err(norm(t),norm(h)); r.append((e,n,h,x))
      if not e: break
    r.sort(key=lambda q:q[0]); out[k]=r[0]; pickle.dump(out,open(f,'wb')); print(k,r[0][0],r[0][1],round(len(r[0][3])/SR,2),'' if not r[0][0] else '<<< '+str([q[2] for q in r]),flush=True)
  print('END')
