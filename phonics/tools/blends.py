# whole words with joined consonants, for Letter play. usage: blends.py shard of
import sys,os,json,pickle
from beewords import LEX,OV
END='wind sand land band stand end bend send mend lend spend pond bond fund went sent bent dent rent hunt mint hint camp damp ramp stamp bump dump lump limp stump silk sulk help yelp felt melt gift lift left soft raft best rest test west vest pest chest fast last past mast cast list mist fist dust must rust just lost cost frost desk mask ask task dusk bank tank thank drank think drink wink sunk trunk junk self shelf golf elf wasp crisp next text act fact long song king strong'.split()
START='flat flap flip flop slip slap sled slim slug slot plum plus plan club clam clip glad blob grab grin grass grip crib cross drip drop drag trap trip trot trim brick spot spin spit spell skip skin skid snap snip snack sniff swing smell step stem stick stuck still spring string splash scrub strap split twig twin twist green sleep sweet speed clean speak dream cream'.split()
ODD='kind find mind cold gold hold old told want salt small child wild'.split()   # the letters do not say these: letters first, then the word
have=json.load(open('/home/user/Gatepass/phonics/snd/index.json'))['clips']
W=[w for w in dict.fromkeys(END+START+ODD) if 'w.'+w not in have]
P={w:(LEX.get(w) or OV.get(w)) for w in W}; P['wind']='wˈɪnd'
if __name__=='__main__':
  if sys.argv[1]=='list': print(len(W),[w for w in W if not P[w]]); print(' '.join(f'{w}:{P[w]}' for w in W)); sys.exit()
  from core2 import *; from asr import asr,dd,same; from build_enc import rt
  HO=[set(q.split()) for q in 'sent cent scent|mist missed|past passed|find fined|told tolled|mind mined|band banned|act acked|plum plumb|cast caste|rest wrest|rust russed|step steppe|sweet suite|dusk dust|bank banc|wind wined|drip dripped'.split('|') if q not in('dusk dust','drip dripped','wind wined')]
  ok=lambda a,b: same(a,b) or any(a in s and b in s for s in HO)
  sh,of=int(sys.argv[1]),int(sys.argv[2]); out={}
  for w in W[sh::of]:
    r=[]
    for pre,sp in(('ˈiːzi. ',.8),('ðə blˈu ',.8),('ɐ sˈɔft ',.72),('jˈɛs, ',.9),('ˈiːzi. ',.68)):
      x=cut(*synl([P[w]],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.012,maxpre=.12).astype(np.float32); y=rt(x)
      h=[dd(asr(y))]
      if ok(w,h[0]): h.append(dd(asr(np.concatenate([np.zeros(6000),y*.6]))))
      n=sum(ok(w,q) for q in h); r.append((n,h,x))
      if n==2: break
    r.sort(key=lambda q:-q[0]); out[w]=r[0]; pickle.dump(out,open(f'bl_{sh}.pkl','wb')); print(w,r[0][0],round(len(r[0][2])/SR,2),'' if r[0][0]==2 else '<<< '+str([q[1] for q in r]),flush=True)
  print('END')
