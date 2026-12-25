# beats the sound library lacks
import sys,pickle; from core2 import *; import lib; from five import ph,U; lib.AL['A_']=['a']; U['I']=['A_','j']
T={'pilˈO':0} and {'0.ie.':'ˈI','l.oa.':'lˈO','d.oa.':'dˈO','sp.ie.':'spˈI','fl.o.':'flˈɒ','fl.ow.':'flˈW','k.uu.':'kˈʊ','k.uu.k':'kˈʊk'}
out={}
for k,p in T.items():
  r=[]
  for sp in(.62,.72,.84):
    for pre in('ˈiːzi. ','jˈɛs, '):
      x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.035); l=lib.lp(x); d=len(x)/SR
      r.append((float(lib.score(l,ph(p)))+max(0,.26-d)*40+max(0,d-.8)*30,lib.greedy(l),round(d,2),sp,x.astype(np.float32)))
  r.sort(key=lambda q:q[0]); out[k]=r[0][4]; print(k,[(round(q[0],1),)+q[1:4] for q in r[:2]],flush=True)
pickle.dump(out,open('six_b.pkl','wb')); print('END')
