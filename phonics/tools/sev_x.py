# weak beats: say a longer word and cut the ending off. usage: sev_x.py  (writes sev_x.pkl, only takes that score better)
import sys,pickle; from core2 import *; import lib; from sev_b import T,ph
F={'sp.a.':['spˈæt','spˈæk'],'st.e.':['stˈɛp','stˈɛk'],'p.u.mp':['pˈʌmp','pˈʌmps'],'b.oa.':['bˈOt'],'l.ai.':['lˈAk','lˈAt'],'gw.i.':['ɡwˈɪk'],'sk.oo.':['skˈup','skˈut'],'sk.oo.t':['skˈut'],'pr.e.':['pɹˈɛt'],'r.oo.st':['ɹˈust'],'gw.i.n':['ɡwˈɪn'],'sk.o.':['skˈɒt'],'r.oa.':['ɹˈOp']}
if __name__=='__main__':
  sh=int(sys.argv[1]); out={}
  for k,W in list(F.items())[sh::2]:
    r=[]
    for f in W:
      for sp in(.66,.8):
        for pre in('ɐ ɡˈʊd ','ˈiːzi. '):
          x=cut(*synl([f],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.02)
          if f!=T[k] and k!='p.u.mp':
            n=240; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x)-n,n)]); p=int(np.argmax(e)); q=np.where(e[p:]<.12*e.max())[0]
            if not len(q): continue
            x=x[:(p+q[0])*n].copy(); x[-1200:]*=np.linspace(1,0,1200)
          l=lib.lp(x); d=len(x)/SR; r.append((float(lib.score(l,ph(T[k])))+max(0,.26-d)*40,lib.greedy(l),round(d,2),f,x.astype(np.float32)))
    r.sort(key=lambda q:q[0]); print(k,[(round(q[0],1),)+q[1:4] for q in r[:3]],flush=True); out[k]=r[0]; pickle.dump(out,open(f'sev_xc{sh}.pkl','wb'))
  print('END')
