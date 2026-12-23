# consonant sounds with a very short "uh", endings, phrases, and "bin"
import gen,lib,pickle
from core2 import *
H=dict(voice='heart'); out={}
C=dict(b='b',k='k',d='d',f='f',g='ɡ',h='h',j='dʒ',l='l',m='m',n='n',p='p',r='ɹ',s='s',t='t',v='v',w='w',y='j',z='z',sh='ʃ',ch='tʃ',th='θ',qu='kw')
for k,p in C.items():
  r=[]
  for v,pre in(('ˈʌ','ˈiːzi. '),('ə','ˈiːzi. '),('ˈʌ','jˈɛs, ')):
    x=cut(*synl([p+v],pre=pre,sep='. — ',speed=.8,**H)[0],rel=.035)
    n=int((.27 if k in 'b k d g p t j ch'.split() else .4)*SR)
    if len(x)>n: x=x[:n].copy(); f=int(.1*SR); x[-f:]*=np.linspace(1,0,f)**1.5
    l=lib.lp(x); s=lib.score(l,gen.SC.get(p,[p])+['ʌ']); s+=max(0,.2-len(x)/SR)*60; r.append((s,lib.greedy(l),round(len(x)/SR,2),x))
  r.sort(key=lambda q:q[0]); print(k,[(round(float(q[0]),1),)+q[1:3] for q in r]); out['c.'+k]=r[0][3]
for k,a,b in(('x','sˈɪ','ks'),('ng','sˈɪ','ŋ')):
  w,s,e=synl([a,b,'. — '],sep='',speed=.6,**H)[1]; x=cut(w,s,e,maxpre=.0,rel=.035); out['c.'+k]=x; print(k,len(x)/SR,lib.greedy(lib.lp(x)))
for k,p,e in(('make','kæn ju mˈAk',', '),('well','wˈɛl dˈʌn','! '),('yes','jˈɛs','! '),('did','ju dˈɪd ɪt','! '),('great','ɡɹˈAt','! '),('wow','wˈW','! ')):
  x=cut(*synl([p],sep=e+'— ',speed=.95,**H)[0],rel=.035); out['p.'+k]=x; print(k,round(len(x)/SR,2))
r=[]
for vo in('heart',dict(heart=.7,emma=.3),dict(heart=.6,isabella=.4),dict(heart=.7,bella=.3)):
  for sp in(.65,.75,.85):
    for w in('bˈɪn','tˈɪn'):
      x=cut(*synl([w],voice=vo,sep='. — ',speed=sp)[0],rel=.035); l=lib.lp(x); r.append((w,float(lib.score(l,[w[0],'ɪ','n'])),lib.greedy(l),formants(x),str(vo),sp,x))
r.sort(key=lambda q:q[1])
for w in('bˈɪn','tˈɪn'): z=[q for q in r if q[0]==w]; print([q[1:6] for q in z[:4]]); pickle.dump(z[0][6].astype(np.float32),open(f'hard_{w[0]}in.pkl','wb'))
pickle.dump({k:x.astype(np.float32) for k,x in out.items()},open('singles.pkl','wb'))
