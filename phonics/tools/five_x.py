import sys,pickle; from five import ph; from core2 import *; import lib; lib.AL['A_']=['a']
T={'snˈæ':['h.snail.3','h.snake.3'],'spˈu':['h.spoon.4'],'skˈAt':['w.skate'],'ˈɛɹ':['0.air.']}
p=list(T)[int(sys.argv[1])]; r=[]
for sp in(.6,.7,.8,.9):
  for pre in('ˈiːzi. ','jˈɛs, ','ðæts ɐ '):
    x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03); l=lib.lp(x); d=len(x)/SR
    r.append((float(lib.score(l,ph(p)))+max(0,.26-d)*40+max(0,d-.9)*30,lib.greedy(l),round(d,2),sp,x.astype(np.float32)))
r.sort(key=lambda q:q[0]); pickle.dump({p:(T[p],r[:4])},open(f'five_x{sys.argv[1]}.pkl','wb')); print(p,[(round(q[0],1),)+q[1:4] for q in r[:3]])
