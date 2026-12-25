import sys,pickle; from core2 import *; from asr import *; from build_enc import rt
w=sys.argv[1]; V=dict(pillow=['pˈɪlO','pˈɪloʊ','pˈɪl O'],puppet=['pˈʌpɪt','pˈʌpət','pˈʌpɛt'])[w]; r=[]
HOM.append({'pillow','pillows'}) if 0 else None
for p in V:
  if any(c not in M for c in p): continue
  for vo in('heart',dict(heart=.75,bella=.25)):
    for sp in(.62,.74,.9):
      for pre in('ɐ sˈɔft ','ˈiːzi. '):
        a=synl([p],voice=vo,pre=pre,sep='. — ',speed=sp)[0]; x=cut(*a,rel=.012,maxpre=.12).astype(np.float32); y=rt(x)
        h=[dd(asr(q)) for q in(y,np.concatenate([np.zeros(6000),y*.6]))]; k=sum(same(w,q) for q in h); r.append((k-(0 if vo=='heart' else .3),h,p,sp,pre,round(len(x)/SR,2),x))
    if max(q[0] for q in r)>=2: break
r.sort(key=lambda q:-q[0]); print(w,[q[:6] for q in r[:4]]); pickle.dump(r[0][6],open(f'sr_{w}.pkl','wb'))
