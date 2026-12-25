import sys,pickle; from core2 import *; import lib; from five import ph,U; lib.AL['A_']=['a']; U.update({'I':['A_','j'],'dʒ':['dʒ'],'ʤ':['dʒ']})
T=dict(q.split() for q in 'a ˈA|b bˈi|c sˈi|d dˈi|e ˈi|f ˈɛf|g dʒˈi|h ˈAtʃ|i ˈI|j dʒˈA|k kˈA|l ˈɛl|m ˈɛm|n ˈɛn|o ˈO|p pˈi|q kjˈu|r ˈɑɹ|s ˈɛs|t tˈi|u jˈu|v vˈi|w dˈʌbəljˌu|x ˈɛks|y wˈI|z zˈi'.split('|'))
import re
def phn(p): return [q for t in re.findall('dʒ|tʃ|ɑɹ|.',re.sub('[ˈˌ]','',p)) for q in U.get(t,[t])]
sh=int(sys.argv[1]); out={}
for k in sorted(T)[sh::2]:
  r=[]
  def go(L):
    for sp,pre in L:
      x=cut(*synl([T[k]],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03); l=lib.lp(x); d=len(x)/SR
      r.append((float(lib.score(l,phn(T[k])))+max(0,.26-d)*40+max(0,d-.75)*30,lib.greedy(l),round(d,2),x.astype(np.float32)))
  go([(.8,'ˈiːzi. '),(.88,'jˈɛs, ')])
  if min(q[0] for q in r)>2.5: go([(.7,'jˈɛs, '),(.95,'ˈiːzi. '),(.8,'ðə lˈɛɾəɹ '),(.7,'ðə lˈɛɾəɹ ')])
  r.sort(key=lambda q:q[0]); out['n.'+k]=r[0][3]; print(k,[(round(q[0],1),)+q[1:3] for q in r[:2]],flush=True); pickle.dump(out,open(f'names_{sh}.pkl','wb'))
if sh==0:
  w=synl(['spˈɛl ðə wˈɜɹd'],voice='heart',pre='',sep=', ',speed=.88)[0]; out['p.spell']=cut(*w,rel=.012,maxpost=.4).astype(np.float32); pickle.dump(out,open('names_0.pkl','wb'))
print('END')
