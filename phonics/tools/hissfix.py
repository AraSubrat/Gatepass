# find sounds ending in a vowel that carry a stray hiss or a second bump at the end; clean them -> fix_<shard>.pkl
import sys,pickle; from splice import *; from core2 import SR,synl,cut; from concurrent.futures import ThreadPoolExecutor as TP
def fr(x,n=240):
  m=max(0,(len(x)-480)//n+1); w=np.hanning(480); F=[abs(np.fft.rfft(x[i*n:i*n+480]*w))**2 for i in range(m)]; h=int(3500*480/SR)
  return np.array([np.sqrt((x[i*n:i*n+480]**2).mean()) for i in range(m)]),np.array([f[h:].sum()/(f.sum()+1e-12) for f in F])
def end(x):
  "sample where the vowel really ends"
  e,h=fr(x); pk=int(np.argmax(np.where(h<.3,e,0))); last=len(e)
  for i in range(pk,len(e)):
    if h[i]>.35: last=i; break
    if e[i]<.3*e[pk] and e[i:].max()>2.2*e[i] and e[i:].max()>.3*e[pk]: last=i; break
  left=e[last:].max() if last<len(e) else 0
  return last*240+120,left/e[pk],pk*240/SR
def trim(x):
  t,l,_=end(x); y=x[:t].copy(); f=min(len(y),int(.045*SR)); y[-f:]*=np.linspace(1,0,f)**1.5; return y
if __name__=='__main__':
  if sys.argv[1]=='scan':
    ks=[k for k in C if k.count('.')==2 and k.endswith('.') and k[0]!='h' and k[:2] not in('w.','m.','s.') or re.match(r'(m|s|w)\.(a|e|i|o|u|ee|oo|ar|or|er|ai|oa|ie|ow|oy|uu|air)\.$',k)]
    with TP(4) as t: X=dict(zip(ks,t.map(clip,ks)))
    bad={}; 
    for k,x in X.items():
      t,l,pk=end(x)
      if l>.12: bad[k]=(round(l,2),round(len(x)/SR,2),round(t/SR,2),trim(x))
    print(len(ks),'scanned',len(bad),'with a stray end'); print(' '.join(f'{k}{v[0]}/{v[1]}>{v[2]}' for k,v in sorted(bad.items(),key=lambda q:-q[1][0])[:70])); pickle.dump(bad,open('hiss.pkl','wb'))
  else:
    import lib; out={}
    for v,p,want in(('a','æ','æ'),('e','ɛ','ɛ'),('i','ɪ','ɪ'),('o','ɒ','ɑɒɔ'),('u','ʌ','ʌ')):
      if v!=sys.argv[2]: continue
      r=[]
      for pre,sep in(('ˈiːzi. ','. — '),('jˈɛs, ','. — '),('ˈiːzi. ',', '),('ðə ','. ')):
        for sp in(.6,.72,.85):
          x=cut(*synl(['ˈ'+p],voice='heart',pre=pre,sep=sep,speed=sp)[0],rel=.03).astype(np.float32); y=trim(x); d=len(y)/SR
          g=lib.greedy(lib.lp(np.concatenate([np.zeros(2400,np.float32),y,np.zeros(2400,np.float32)]))); r.append((abs(d-.34)*4+(0 if g in list(want) else 2 if any(q in g for q in want) else 4),g,round(d,2),y))
      r.sort(key=lambda q:q[0]); out[f'0.{v}.']=r[0][3]; print(v,[q[:3] for q in r[:4]],flush=True)
    pickle.dump(out,open(f'vow_{sys.argv[2]}.pkl','wb'))
