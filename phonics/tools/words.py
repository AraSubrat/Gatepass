import pickle,random,re,sys,os; from core2 import *; from asr import *
s=open('extra.py').read(); CARD=re.search("CARD='(.*?)'",s)[1]; TR=re.search("TR='(.*?)'",s)[1]
def us(p):
  p=p.replace('eɪ','A').replace('aɪ','I').replace('aʊ','W').replace('əʊ','O').replace('ɔɪ','Y').replace('eə','ɛɹ').replace('ɔːt','ɔtəɹ') if 'wˈɔːtə' not in p else 'wˈɔtəɹ'
  p=p.replace('ɜː','ɜɹ').replace('ɑː','ɑɹ').replace('ː','').replace('a','æ')
  return p
ws=[(n,us(p)) for n,p in (q.split(' ') for q in (CARD+'|'+TR).split('|'))]
sh=int(sys.argv[1]); ws=ws[sh::2]; card={q.split(' ')[0] for q in CARD.split('|')}
best={}; 
for t,(sp,sep) in enumerate([(.75,'. — '),(.85,'. — '),(.7,'. … '),(.8,'! — '),(.65,'. — '),(.9,'. — ')]):
  todo=[w for w in ws if w[0] not in best or not best[w[0]][0]]; random.Random(t).shuffle(todo)
  for k in range(0,len(todo),4):
    g=todo[k:k+4]
    for (n,p),q in zip(g,synl([x[1] for x in g],voice='heart',sep=sep,speed=sp)):
      x=cut(*q,rel=.035); h=dd(asr(x)); ok=same(n,h); hs=best[n][3] if n in best else []
      if n not in best or ok: best[n]=(ok,h,x.astype(np.float32),hs+[h])
      else: best[n]=(best[n][0],best[n][1],best[n][2],hs+[h])
print('misheard',{n:(dict(ws)[n],b[3]) for n,b in best.items() if not b[0]}, len(best))
pickle.dump({n:b[2] for n,b in best.items()},open(f'words{sh}.pkl','wb'))
