# open syllables (ka, ki...) matter most: extra candidates, best kept
import gen,lib,pickle,os,sys
from core2 import *
out={}
for o in sys.argv[1:]:
  o='' if o=='0' else o
  for v,p in gen.SV.items():
    its=[gen.ON[o]+'ˈ'+p+x for x in('','h','ː')]; r=[]
    for sp in(.72,.85):
      for q,ph in zip(synl(its,voice='heart',sep='. — ',speed=sp),its):
        x=cut(*q,rel=.05); n=int(.5*SR)
        if len(x)>n: x=x[:n].copy(); f=int(.08*SR); x[-f:]*=np.linspace(1,0,f)
        s,f=gen.judge(x,v,gen.units(o,v,'')); r.append((float(s),f,x.astype(np.float32),lib.greedy(lib.lp(x))))
    b=min(r,key=lambda q:q[0]); out[f"{o or '0'}.{v}."]=b; print(o or '0',v,round(b[0],1),b[1],b[3],round(len(b[2])/SR,2),flush=True)
pickle.dump(out,open(f"cv_{sys.argv[1]}.pkl",'wb'))
