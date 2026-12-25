import pickle; from core2 import *; import lib; from five import ph; r=[]
for full in('flˈɒp','flˈɒk'):
  for sp in(.62,.72):
    for pre in('ˈiːzi. ','jˈɛs, '):
      x=cut(*synl([full],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03); n=240; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x)-n,n)]); pk=int(np.argmax(e)); q=np.where(e[pk:]<.12*e.max())[0]
      if len(q): y=x[:(pk+q[0])*n].copy(); f=int(.05*SR); y[-f:]*=np.linspace(1,0,f); l=lib.lp(y); r.append((float(lib.score(l,ph('flˈɒ'))),lib.greedy(l),round(len(y)/SR,2),y.astype(np.float32)))
r.sort(key=lambda q:q[0]); print('flo',[q[:3] for q in r[:4]]); pickle.dump(r[0][3],open('sr_flo.pkl','wb'))
