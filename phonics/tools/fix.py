import gen,lib,pickle
from core2 import *
o=pickle.load(open('singles.pkl','rb')); H=dict(voice='heart')
for k,p,u in(('f','f',['f','ʌ']),('th','θ',['θ','ʌ']),('v','v',['v','ʌ']),('qu','kw',['k','w','ʌ']),('m','m',['m','ʌ']),('y','j',['j','ʌ']),('r','ɹ',['ɹ','ʌ'])):
  r=[]
  for v in('ˈʌ','ˈə','ə'):
    for pre,sp in(('ˈiːzi. — ',.7),('jˈɛs. — ',.8),('ˈiːzi. … ',.9)):
      x=cut(*synl([p+v],pre=pre,sep='. — ',speed=sp,**H)[0],rel=.01 if k in('f','th') else .025); n=int(.42*SR)
      if len(x)>n: x=x[:n].copy(); f=int(.1*SR); x[-f:]*=np.linspace(1,0,f)**1.5
      l=lib.lp(x); r.append((lib.score(l,u),lib.greedy(l),round(len(x)/SR,2),x))
  r.sort(key=lambda q:q[0]); print(k,[(round(float(q[0]),1),)+q[1:3] for q in r[:4]]); o['c.'+k]=r[0][3]
r=[]
for w in('sˈɪks','bˈɒks','fˈɪks'):
  for sp in(.6,.75):
    a,b=w[:-2],'ks'; W,s,e=synl([a,b,'. — '],sep='',speed=sp,**H)[1]
    x=cut(W,s,e,maxpre=0,maxpost=.12,rel=.03); 
    if len(x)>.3*SR: x=x[:int(.3*SR)].copy(); x[-900:]*=np.linspace(1,0,900)
    l=lib.lp(x); r.append((lib.score(l,['k','s']),lib.greedy(l),len(x)/SR,x))
r.sort(key=lambda q:q[0]); print('x',[q[:3] for q in r]); o['c.x']=r[0][3]
pickle.dump(o,open('singles.pkl','wb'))
