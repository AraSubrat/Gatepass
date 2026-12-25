import sys,pickle,glob; from lv2 import *
import re
have={}
for f in glob.glob('lv2_?3.pkl'):
  for p,(ks,r) in pickle.load(open(f,'rb')).items():
    for k in ks: have[k]=(p,r)
idx=__import__('json').load(open('/home/user/Gatepass/phonics/snd/index.json'))['clips']
todo={}
for w,(f,a,b) in W2.items():
  if w=='hand': continue
  if 'w.'+w not in have and 'w.'+w not in idx: todo['w.'+w]=f
  if w in 'frog flag crab drum plug tree star'.split(): todo[f'h.{w}.2']=a; todo[f'h.{w}.3']=b
  if w in('boat','goat','book'): todo[f'h.{w}.3']=b
todo['0.oa.']='ˈO'; todo['0.uu.']='ˈʊ'
byp={}
for k,p in todo.items():
  if k in have and have[k][1][0][0]<4: continue
  byp.setdefault(p,[]).append(k)
if sys.argv[1]=='list': print(byp); sys.exit()
out={}
for p in sorted(byp)[int(sys.argv[1])::4]:
  r=list(have[byp[p][0]][1]) if byp[p][0] in have else []
  for sp in(.62,.72,.85):
    for pre in('ˈiːzi. ','ðæts ɐ '):
      x=cut(*synl([p],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03); l=lib.lp(x); d=len(x)/SR
      r.append((float(lib.score(l,ph(p)))+max(0,.26-d)*40+max(0,d-.85)*30,lib.greedy(l),round(d,2),sp,x.astype(np.float32)))
  r.sort(key=lambda q:q[0]); out[p]=(byp[p],r[:4]); print(p,byp[p],[(round(q[0],1),)+q[1:4] for q in r[:2]],flush=True)
pickle.dump(out,open(f'lv3_{sys.argv[1]}.pkl','wb'))
