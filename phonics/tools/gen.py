import sys,os,pickle,random,time
sys.path.insert(0,'/tmp/claude-0/s/794459754405/scratchpad')
from core2 import *
import lib
ON={'':'','b':'b','k':'k','d':'d','f':'f','g':'ɡ','h':'h','j':'dʒ','l':'l','m':'m','n':'n','p':'p','r':'ɹ','s':'s','t':'t','v':'v','w':'w','y':'j','z':'z','sh':'ʃ','ch':'tʃ','th':'θ','qu':'kw'}
SV=dict(a='æ',e='ɛ',i='ɪ',o='ɒ',u='ʌ'); LV=dict(ee='iː',oo='uː',ar='ɑːɹ',er='ɜːɹ'); LV['or']='ɔːɹ'
CO={'b':'b','k':'k','d':'d','f':'f','g':'ɡ','j':'dʒ','l':'l','m':'m','n':'n','p':'p','s':'s','t':'t','v':'v','x':'ks','z':'z','sh':'ʃ','ch':'tʃ','th':'θ','ng':'ŋ'}
LC=[c for c in CO if c not in('g','j','x','ng')]
TG=dict(a=(890,1920),e=(780,2090),i=(490,2470),o=(820,1270),u=(840,1570))
SC={'ks':['k','s'],'kw':['k','w']}
def units(o,v,c):
  P={**SV,**LV}[v]; f=lambda x:SC.get(x,[x]) if x else []
  P={'ɔːɹ':['ɔ','ɹ'],'ɜːɹ':['ɹ̩'],'ɑːɹ':['ɑ','ɹ'],'æ':['a']}.get(P,[P]); return f(ON[o])+P+(f(CO[c]) if c else [])
def items(o):
  r=[(f'{o}.{v}.{c}',ON[o]+'ˈ'+p+(CO[c] if c else ''),v,units(o,v,c)) for v,p in SV.items() for c in ['']+list(CO)]
  return r+[(f'{o}.{v}.{c}',ON[o]+'ˈ'+p+(CO[c] if c else ''),v,units(o,v,c)) for v,p in LV.items() for c in ['']+LC]
def judge(x,v,u):
  d=len(x)/SR; s=lib.score(lib.lp(x),u)
  lo,hi=(.24,.62) if len(u)<3 else(.34,.85)
  s+=max(0,lo-d)*40+max(0,d-hi)*30; f=[0,0]
  if v in TG:
    f=formants(x); s+=min(12,(abs(np.log(f[0]/TG[v][0]))*8+abs(np.log(f[1]/TG[v][1]))*14)) if f[0] else 12
  return s,f
def run(o,takes=1):
  best={}; its=items(o); rnd=random.Random(o)
  for t in range(takes+2):
    todo=its if t<takes else [i for i in its if best[i[0]][0]>9]
    rnd.shuffle(todo)
    for k in range(0,len(todo),5):
      g=todo[k:k+5]
      for (key,ph,v,u),(w,a,b) in zip(g,synl([q[1] for q in g],voice='heart',sep='. — ',speed=(.78,.7,.84)[t])):
        x=cut(w,a,b,rel=.035); s,f=judge(x,v,u)
        if key not in best or s<best[key][0]: best[key]=(s,f,x.astype(np.float32))
  pickle.dump(best,open(f'bank/{o or "0"}.pkl','wb')); return best
if __name__=='__main__':
  for o in sys.argv[1:]:
    o='' if o=='0' else o; t=time.time(); b=run(o); s=[q[0] for q in b.values()]; print(o or '0',len(b),'median',round(np.median(s),1),'bad',sum(q>13 for q in s),round(time.time()-t),flush=True)
