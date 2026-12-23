import sys,pickle; from core2 import *; from asr import *; from build_enc import rt
T=dict(hen='hˈɛn',fan='fˈæn',jet='dʒˈɛt',bin='bˈɪn',nut='nˈʌt',hut='hˈʌt'); n=sys.argv[1]; p=T[n]; r=[]
for vo in('heart',dict(heart=.7,emma=.3),dict(heart=.6,isabella=.4),dict(heart=.6,bella=.4)):
  for sp in(.68,.8):
    for pre in('ˈiːzi. ','ðæts ɐ '):
      x=cut(*synl([p],voice=vo,pre=pre,sep='. — ',speed=sp)[0],rel=.025 if n in('fan','hen','hut') else .035)
      h=[dd(asr(y)) for y in(x,rt(x),np.concatenate([np.zeros(6000),rt(x)*.6]))]; r.append((sum(same(n,q) for q in h),h,str(vo),sp,x))
r.sort(key=lambda q:-q[0]); print(n,[q[:4] for q in r[:3]],flush=True)
if r[0][0]>=2: pickle.dump(r[0][4].astype(np.float32),open(f'hard_{n}.pkl','wb'))
