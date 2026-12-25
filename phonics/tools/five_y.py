import sys,pickle; from core2 import *
which=sys.argv[1]
if which in('whale','wheel'):
  from asr import *; from build_enc import rt
  HOM.append({'whale','wail'})
  V=dict(whale=['wˈAəl','wˈAːl','hwˈAl','wˈAᵊl'],wheel=['wˈiːl','wˈil','wˈiəl','hwˈil'])[which]; r=[]
  for p in V:
    if any(c not in M for c in fix(p)): print('skip',p); continue
    for sp in(.6,.72,.85):
      for pre in('ðə blˈu ','ˈiːzi. '):
        x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03).astype(np.float32); y=rt(x)
        h=[dd(asr(q)) for q in(y,np.concatenate([np.zeros(6000),y*.6]),np.concatenate([np.zeros(12000),y]))]; r.append((sum(same(which,q) for q in h),h,p,sp,pre,round(len(x)/SR,2),x))
  r.sort(key=lambda q:-q[0]); print(which,[q[:6] for q in r[:4]]); pickle.dump(r[0][6],open(f'fy_{which}.pkl','wb'))
else:
  import lib; from five import ph; full,goal,name=dict(sna=('snˈæp','snˈæ','sna'),spoo=('spˈup','spˈu','spoo'),wha=('snˈæt','snˈæ','sna2'))[which]; r=[]
  for sp in(.6,.68,.76):
    for pre in('ˈiːzi. ','ðæts ɐ ','jˈɛs, '):
      x=cut(*synl([full],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03); n=240; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x)-n,n)])
      pk=int(np.argmax(e)); q=np.where(e[pk:]<.12*e.max())[0]
      if not len(q): continue
      y=x[:(pk+q[0])*n].copy(); f=int(.05*SR); y[-f:]*=np.linspace(1,0,f); l=lib.lp(y); r.append((float(lib.score(l,ph(goal))),lib.greedy(l),round(len(y)/SR,2),sp,y.astype(np.float32)))
  r=[q for q in r if q[1][0]=='s'] or r; r.sort(key=lambda q:q[0]); print(which,[q[:4] for q in r[:4]]); pickle.dump(r[0],open(f'fy_{name}.pkl','wb'))
