# level 2: blended part-words ("fr","fro"), new whole words, two extra vowel sounds, one phrase
import sys,pickle; from core2 import *; import lib
W2={'frog':('fɹˈɒɡ','fɹˈʌ','fɹˈɒ'),'flag':('flˈæɡ','flˈʌ','flˈæ'),'crab':('kɹˈæb','kɹˈʌ','kɹˈæ'),'drum':('dɹˈʌm','dɹˈʌ','dɹˈʌ'),'plug':('plˈʌɡ','plˈʌ','plˈʌ'),
'tent':('tˈɛnt','tˈɛ','tˈɛn'),'nest':('nˈɛst','nˈɛ','nˈɛs'),'lamp':('lˈæmp','lˈæ','lˈæm'),'milk':('mˈɪlk','mˈɪ','mˈɪl'),'hand':('hˈænd','hˈæ','hˈæn'),'belt':('bˈɛlt','bˈɛ','bˈɛl'),'sink':('sˈɪŋk','sˈɪ','sˈɪn'),
'fish':('fˈɪʃ','fˈɪ','fˈɪs'),'ship':('ʃˈɪp','ʃˈʌ','ʃˈɪ'),'duck':('dˈʌk','dˈʌ','dˈʌk'),'sock':('sˈɒk','sˈɒ','sˈɒk'),'lock':('lˈɒk','lˈɒ','lˈɒk'),'rock':('ɹˈɒk','ɹˈɒ','ɹˈɒk'),
'bell':('bˈɛl','bˈɛ','bˈɛl'),'doll':('dˈɒl','dˈɒ','dˈɒl'),'ring':('ɹˈɪŋ','ɹˈɪ','ɹˈɪn'),'king':('kˈɪŋ','kˈɪ','kˈɪn'),'wing':('wˈɪŋ','wˈɪ','wˈɪn'),
'moon':('mˈun','mˈɒ','mˈu'),'boat':('bˈOt','bˈɒ','bˈO'),'goat':('ɡˈOt','ɡˈɒ','ɡˈO'),'leaf':('lˈif','lˈɛ','lˈi'),'tree':('tɹˈi','tɹˈʌ','tɹˈɛ'),'star':('stˈɑɹ','stˈʌ','stˈæ'),
'bird':('bˈɜɹd','bˈɪ','bˈɜɹ'),'corn':('kˈɔɹn','kˈɒ','kˈɔɹ'),'fork':('fˈɔɹk','fˈɒ','fˈɔɹ'),'book':('bˈʊk','bˈɒ','bˈʊ')}
import re
U={'O':['o'],'ɒ':['ɒ'],'æ':['a'],'ɔɹ':['ɔ','ɹ'],'ɜɹ':['ɹ̩'],'ɑɹ':['ɑ','ɹ']}
def ph(p): return [q for t in re.findall('ɔɹ|ɜɹ|ɑɹ|.',p.replace('ˈ','')) for q in U.get(t,[t])]
for _w in('king','wing','rock'): W2.pop(_w)
if __name__=='__main__':
  todo={}
  for w,(f,a,b) in W2.items(): todo['w.'+w]=f; todo[f'h.{w}.2']=a; todo[f'h.{w}.3']=b
  todo['0.oa.']='ˈO'; todo['0.uu.']='ˈʊ'
  sh=int(sys.argv[1]); byp={}
  for k,p in todo.items(): byp.setdefault(p,[]).append(k)
  out={}
  for p in (sorted(byp)[sh//2::3][sh%2::2] if len(sys.argv)>2 else sorted(byp)[sh::3]):
    r=[]
    for sp in(.68,.78):
      for pre in('ˈiːzi. ','jˈɛs, '):
        x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.035); l=lib.lp(x); d=len(x)/SR
        s=lib.score(l,ph(p))+max(0,.26-d)*40+max(0,d-.85)*30; r.append((float(s),lib.greedy(l),round(d,2),sp,x.astype(np.float32)))
    r.sort(key=lambda q:q[0]); out[p]=(byp[p],r[:4]); print(p,byp[p],[(round(q[0],1),)+q[1:4] for q in r[:2]],flush=True)
  if sh==0:
    for k,p,e in(('level','ju Opənd ɐ nˈu lˈɛvəl','! '),): out[p]=(['p.'+k],[(0,'',0,0,cut(*synl([p],sep=e+'— ',speed=.95,voice='heart')[0],rel=.035).astype(np.float32))])
  pickle.dump(out,open(f'lv2_{sys.argv[1]}{len(sys.argv)}.pkl','wb'))
