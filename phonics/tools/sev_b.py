# level 5 beats the sound library lacks
import sys,pickle; from core2 import *; import lib; from five import ph,U; lib.AL['A_']=['a']; U['ʤ']=['dʒ']
T=dict(q.split() for q in 'r.ai. ɹˈA|r.ai.n ɹˈAn|m.ai. mˈA|m.ai.l mˈAl|k.ai. kˈA|k.ai.k kˈAk|l.ai. lˈA|b.oa. bˈO|r.oa. ɹˈO|n.oa. nˈO|t.oa. tˈO|t.oa.s tˈOs|t.oa.st tˈOst|r.oo.st ɹˈust|sn.o. snˈɒ|sn.oa. snˈO|st.e. stˈɛ|st.er. stˈɜɹ|tr.i. tɹˈɪ|tr.i.k tɹˈɪk|tr.i.ch tɹˈɪtʃ|tr.u. tɹˈʌ|tr.u.m tɹˈʌm|sp.a. spˈæ|pr pɹˈʌ|pr.e. pɹˈɛ|pr.e.t pɹˈɛt|pr.i. pɹˈɪ|pr.i.n pɹˈɪn|pr.i.nt pɹˈɪnt|sw swˈʌ|sw.e. swˈɛ|sw.e.t swˈɛt|gl.a. ɡlˈæ|gl.a.s ɡlˈæs|sk.o. skˈɒ|sk.oo. skˈu|sk.oo.t skˈut|gw.i. ɡwˈɪ|gw.i.n ɡwˈɪn|p.u.mp pˈʌmp'.split('|'))
if __name__=='__main__':
  sh=int(sys.argv[1]); only=sys.argv[2:]; out={}
  def take(p,sp,pre):
    x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03); l=lib.lp(x); d=len(x)/SR
    return (float(lib.score(l,ph(p)))+max(0,.26-d)*40+max(0,d-.8)*30,lib.greedy(l),round(d,2),sp,x.astype(np.float32))
  for k in (only or sorted(T)[sh::2]):
    r=[take(T[k],s,q) for s,q in((.68,'ˈiːzi. '),(.78,'jˈɛs, '))]
    if only or min(q[0] for q in r)>3: r+=[take(T[k],s,q) for s,q in((.62,'jˈɛs, '),(.85,'ˈiːzi. '),(.72,'ðæts ɐ '),(.85,'ðæts ɐ '))]
    r.sort(key=lambda q:q[0]); out[k]=r[0][4]; pickle.dump(out,open(f'sev_b{sh}.pkl','wb')); print(k,[(round(q[0],1),)+q[1:4] for q in r[:2]],flush=True)
  print('END')
