# level 3: whole words, blended starts, long vowel sounds. usage: five.py shard | list
import sys,pickle,json,re
W3={ # word: whole, then the start after 2,3,4 letters ('' = the letter rules already say it right)
'train':('tɹˈAn','tɹˈʌ','tɹˈæ','tɹˈA'),'snail':('snˈAl','snˈʌ','snˈæ','snˈA'),'snake':('snˈAk','snˈʌ','snˈæ','snˈæk'),'grape':('ɡɹˈAp','ɡɹˈʌ','ɡɹˈæ','ɡɹˈæp'),
'skate':('skˈAt','skˈʌ','skˈæ','skˈæt'),'globe':('ɡlˈOb','ɡlˈʌ','ɡlˈɒ','ɡlˈɒb'),'stone':('stˈOn','stˈʌ','stˈɒ','stˈɒn'),'whale':('wˈAl','','',''),
'house':('hˈWs','','hˈW','hˈWs'),'mouse':('mˈWs','','mˈW','mˈWs'),'cloud':('klˈWd','klˈʌ','klˈɒ','klˈW'),'crown':('kɹˈWn','kɹˈʌ','kɹˈɒ','kɹˈW'),
'horse':('hˈɔɹs','','',''),'shark':('ʃˈɑɹk','','',''),'shirt':('ʃˈɜɹt','','',''),'chair':('tʃˈɛɹ','','','tʃˈA'),'sheep':('ʃˈip','','',''),'wheel':('wˈil','','',''),'teeth':('tˈiθ','','',''),
'spoon':('spˈun','spˈʌ','spˈɒ','spˈu'),'broom':('bɹˈum','bɹˈʌ','bɹˈɒ','bɹˈu'),'beach':('bˈitʃ','','',''),'peach':('pˈitʃ','','',''),'bread':('bɹˈɛd','bɹˈʌ','bɹˈɛ','bɹˈɛ'),
'truck':('tɹˈʌk','tɹˈʌ','tɹˈʌ','tɹˈʌk'),'clock':('klˈɒk','klˈʌ','klˈɒ','klˈɒk'),'brush':('bɹˈʌʃ','bɹˈʌ','bɹˈʌ','bɹˈʌs'),'plant':('plˈænt','plˈʌ','plˈæ','plˈæn'),
'shell':('ʃˈɛl','','',''),'dress':('dɹˈɛs','dɹˈʌ','dɹˈɛ','dɹˈɛs'),'skunk':('skˈʌŋk','skˈʌ','skˈʌ','skˈʌn')}
U={'O':['o','w'],'A':['e','j'],'W':['A_','w'],'ɒ':['ɒ'],'æ':['a'],'ɔɹ':['ɔ','ɹ'],'ɜɹ':['ɹ̩'],'ɑɹ':['ɑ','ɹ'],'tʃ':['tʃ']}
def ph(p): return [q for t in re.findall('ɔɹ|ɜɹ|ɑɹ|tʃ|.',p.replace('ˈ','')) for q in U.get(t,[t])]
todo={}
for w,(f,*pre) in W3.items():
  todo['w.'+w]=f
  for n,p in enumerate(pre,2):
    if p: todo[f'h.{w}.{n}']=p
todo.update({'0.ai.':'ˈA','0.ow.':'ˈW','0.air.':'ˈɛɹ'})
byp={}
for k,p in todo.items(): byp.setdefault(p,[]).append(k)
if __name__=='__main__':
  if sys.argv[1]=='list': print(len(todo),len(byp)); sys.exit()
  from core2 import *; import lib; lib.AL['A_']=['a']
  assert all(q in lib.IDX for p in byp for u in ph(p) for q in lib.AL.get(u,[u])),[u for p in byp for u in ph(p) for q in lib.AL.get(u,[u]) if q not in lib.IDX]
  sh=int(sys.argv[1]); out={}
  def take(p,sp,pre):
    x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.035); l=lib.lp(x); d=len(x)/SR
    return (float(lib.score(l,ph(p)))+max(0,.26-d)*40+max(0,d-.9)*30,lib.greedy(l),round(d,2),sp,x.astype(np.float32))
  for p in sorted(byp)[sh::4]:
    r=[take(p,s,q) for s,q in((.68,'ˈiːzi. '),(.78,'ˈiːzi. '),(.72,'jˈɛs, '))]
    if min(q[0] for q in r)>4: r+=[take(p,s,q) for s,q in((.62,'ðæts ɐ '),(.85,'jˈɛs, '),(.85,'ðæts ɐ '),(.75,'ðæts ɐ '))]
    r.sort(key=lambda q:q[0]); out[p]=(byp[p],r[:4]); pickle.dump(out,open(f'five_{sh}.pkl','wb')); print(p,byp[p],[(round(q[0],1),)+q[1:4] for q in r[:2]],flush=True)
  print('END')
