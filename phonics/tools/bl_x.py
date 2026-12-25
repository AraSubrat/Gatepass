import sys,pickle; from core2 import *; from asr import asr,dd; from build_enc import rt
T=dict(send=['sˈɛnd'],lend=['lˈɛnd'],lost=['lˈɔst','lˈɔːst'],vest=['vˈɛst'],pest=['pˈɛst'],crisp=['kɹˈɪsp'],grin=['ɡɹˈɪn'])
sh=int(sys.argv[1]); out={}
for w in list(T)[sh::2]:
  r=[]
  for p in T[w]:
    for vo in(dict(heart=.6,bella=.4),dict(heart=.6,emma=.4)):
      for pre,sp in(('ðə ',.8),('ˈiːzi. ',.72),('ðə blˈu ',.9)):
        x=cut(*synl([p],voice=vo,pre=pre,sep='. — ',speed=sp)[0],rel=.008,maxpre=.1).astype(np.float32); y=rt(x); h=[dd(asr(y))]
        if h[0]==w: h.append(dd(asr(np.concatenate([np.zeros(6000),y*.6]))))
        r.append((sum(q==w for q in h),h,x))
        if r[-1][0]==2: break
      if r[-1][0]==2: break
    if r[-1][0]==2: break
  r.sort(key=lambda q:-q[0]); out[w]=r[0]; print(w,r[0][0],[q[1] for q in r][:6],flush=True); pickle.dump(out,open(f'bl_x{sh}.pkl','wb'))
print('END')
