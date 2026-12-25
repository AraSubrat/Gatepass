# sound pieces for joining any syllable. onset.vowel.  and  0.vowel.ending   usage: units.py list | units.py shard of
import sys,json,pickle,re
C=json.load(open('/home/user/Gatepass/phonics/snd/index.json'))['clips']
VO=dict(a='æ',e='ɛ',i='ɪ',o='ɒ',u='ʌ',ee='i',oo='u',ar='ɑɹ',**{'or':'ɔɹ'},er='ɜɹ',ai='A',oa='O',ie='I',ow='W',oy='Y',uu='ʊ')
ON={'0':'',**{c:c for c in 'bdfhklmnpstvwz'},'g':'ɡ','r':'ɹ','j':'dʒ','y':'j','ch':'tʃ','sh':'ʃ','th':'θ','qu':'kw'}
CL=dict(bl='bl',br='bɹ',dr='dɹ',dw='dw',fl='fl',fr='fɹ',gl='ɡl',gr='ɡɹ',kl='kl',kr='kɹ',pl='pl',pr='pɹ',sk='sk',sl='sl',sm='sm',sn='sn',sp='sp',st='st',skr='skɹ',spl='spl',spr='spɹ',str='stɹ',skw='skw',sw='sw',thr='θɹ',tr='tɹ',tw='tw',shr='ʃɹ')
CO={**{c:c for c in 'bdfklmnpstvz'},'g':'ɡ','j':'dʒ','ch':'tʃ','sh':'ʃ','th':'θ'}
CC=dict(nd='nd',nt='nt',nk='ŋk',mp='mp',st='st',sk='sk',sp='sp',ft='ft',lt='lt',ld='ld',lk='lk',lp='lp',lf='lf',pt='pt',kt='kt',ts='ts',ps='ps',ks='ks',nz='nz',mz='mz',lz='lz',dz='dz',bz='bz',gz='ɡz',nch='ntʃ',nj='ndʒ',ns='ns')
CE=dict(mpt='mpt',lpt='lpt',nts='nts',nds='ndz',mps='mps',nkt='ŋkt',nks='ŋks',sts='sts',skt='skt',kst='kst',cht='tʃt',sht='ʃt',kts='kts',pts='pts',fts='fts',lts='lts',lds='ldz',lps='lps',lks='lks',ncht='ntʃt',vd='vd',zd='zd',md='md',gd='ɡd',bd='bd',jd='dʒd',ngz='ŋz',ngd='ŋd',vz='vz',fs='fs',ths='θs',lm='lm',lv='lv',lth='lθ',nth='nθ')
CEL='nts nds sts vd zd md bd jd vz fs cht sht mps'.split()
S5='a e i o u'.split(); LONG=[v for v in VO if v not in S5]; NEW='ai oa ie ow oy uu'.split()
T={}
for c,p in {**ON,**CL}.items():
  for v,q in VO.items():
    if v=='uu' and c in CL and c not in('st','br','kr'): continue
    if v=='oy' and c in CL: continue
    T[f'{c}.{v}.']=p+'ˈ'+q
for v,q in VO.items():
  for e,p in CO.items():
    if v=='uu' and e not in('d','k','l','t','sh','g'): continue
    if v=='oy' and e not in('d','l','n','s','z','t'): continue
    T[f'0.{v}.{e}']='ˈ'+q+p
  for e,p in CC.items():
    if v in S5 or (v not in('uu','oy') and e in('nd','nt','st','ld','lt','ts','ps','ks','nz','mz','lz','dz','nk','ns')) and not(v in('ar','or','er') and e in('nk',)): T[f'0.{v}.{e}']='ˈ'+q+p
  for e,p in CE.items():
    if v in S5 or v in 'ee ai ie oa oo ow'.split() and e in CEL: T[f'0.{v}.{e}']='ˈ'+q+p
T.update({f'0.oy.{e}':'ˈY'+e for e in('nt','nts','ld','st','k')}); T['0.oy.nts']='ˈYnts'
T.update({f'0.{v}.{e}':'ˈ'+VO[v]+e for v in 'ee ai ie oa oo ow ar or er'.split() for e in('pt','kt','ft')})
T={k:p for k,p in T.items() if k not in C}
if __name__=='__main__':
  if sys.argv[1]=='list': print(len(T)); sys.exit()
  from core2 import *; import lib; from five import U; import time
  lib.AL['A_']=['a']; U.update({'I':['A_','j'],'Y':['ɔ','j'],'ʊ':['ʊ'],'u':['u']})
  def ph(p): return [q for t in re.findall('ɔɹ|ɜɹ|ɑɹ|tʃ|dʒ|.',p.replace('ˈ','')) for q in U.get(t,[t])]
  def sc(x,p): l=lib.lp(x); d=len(x)/SR; return (float(lib.score(l,ph(p)))+max(0,.24-d)*40+max(0,d-.8)*30,lib.greedy(l),round(d,2))
  sh,of=int(sys.argv[1]),int(sys.argv[2]); import glob; done={k for f in glob.glob('un_*.pkl') for k in pickle.load(open(f,'rb'))} if len(sys.argv)>3 else set(); X='y' if done else ''; ks=[k for k in sorted(T) if k not in done][sh::of]; B={}; t0=time.time()
  R=[(4,.74,'ˈiːzi. '),(4,.84,'jˈɛs, '),(2,.66,'ˈiːzi. '),(1,.78,'ðə '),(1,.92,'jˈɛs, ')]
  R=R[:2]
  for g,sp,pre in R:
    todo=[k for k in ks if k not in B or B[k][0]>3.2]
    for i in range(0,len(todo),g):
      q=todo[i:i+g]
      for k,a in zip(q,synl([T[k] for k in q],voice='heart',pre=pre,sep='. — ',speed=sp)):
        x=cut(*a,rel=.03).astype(np.float32); s=sc(x,T[k])
        if k not in B or s[0]<B[k][0]: B[k]=(*s,x)
    pickle.dump(B,open(f'un_{X}{sh}.pkl','wb')); print(f'round {sp}: {len(todo)} tried, {sum(b[0]>3.2 for b in B.values())} weak, {time.time()-t0:.0f}s',flush=True)
  print('weak',sorted((round(b[0],1),k,b[1]) for k,b in B.items() if b[0]>5)); print('END')
