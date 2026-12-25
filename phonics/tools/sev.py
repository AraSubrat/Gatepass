# level 4 whole words: keep the take the listener understands every time. usage: six.py shard
import sys,pickle; from core2 import *; from asr import *; from build_enc import rt
HOM.extend(set(q.split()) for q in 'cheetah cheeta|leopard leopards|pretzel pretzels|chimney chimneys|raccoon racoon'.split('|'))
W=dict(q.split() for q in 'chicken tʃˈɪkən|sparrow spˈæɹO|pancake pˈænkˌAk|lobster lˈɒbstəɹ|raccoon ɹækˈun|leopard lˈɛpəɹd|lantern lˈæntəɹn|ladybug lˈAdibˌʌɡ|penguin pˈɛŋɡwɪn|balloon bəlˈun|hamster hˈæmstəɹ|printer pɹˈɪntəɹ|cheetah tʃˈitə|pumpkin pˈʌmpkɪn|curtain kˈɜɹtᵊn|dolphin dˈɒlfɪn|cabbage kˈæbɪdʒ|ostrich ˈɒstɹɪtʃ|bathtub bˈæθtˌʌb|pretzel pɹˈɛtsəl|giraffe dʒəɹˈæf|snowman snˈOmˌæn|popcorn pˈɒpkˌɔɹn|trumpet tɹˈʌmpət|toaster tˈOstəɹ|rooster ɹˈustəɹ|mailbox mˈAlbˌɒks|cupcake kˈʌpkˌAk|peacock pˈikˌɒk|lettuce lˈɛtəs|scooter skˈutəɹ|compass kˈʌmpəs|chimney tʃˈɪmni|volcano vɒlkˈAnO|rainbow ɹˈAnbˌO|sweater swˈɛtəɹ|seagull sˈiɡˌʌl|glasses ɡlˈæsəz|blanket blˈæŋkət'.split('|'))
if __name__=='__main__':
  sh=int(sys.argv[1]); out={}
  for w in sorted(W)[sh::3]:
    r=[]
    for sp,pre in((.78,'ˈiːzi. '),(.7,'ˈiːzi. '),(.85,'ðə blˈu '),(.72,'ðə blˈu '),(.9,'jˈɛs, '),(.62,'ˈiːzi. ')):
      x=cut(*synl([W[w]],voice='heart',pre=pre,sep='. — ',speed=sp)[0],rel=.03).astype(np.float32); y=rt(x)
      h=[dd(asr(q)) for q in(y,np.concatenate([np.zeros(6000),y*.6]))]; r.append((sum(same(w,q) for q in h),h,sp,round(len(x)/SR,2),x))
      if r[-1][0]==2: break
    r.sort(key=lambda q:-q[0]); out[w]=r[0][4]; print(w,r[0][:4],'' if r[0][0]==2 else '  <<< '+str([q[1] for q in r]),flush=True); pickle.dump(out,open(f'sev_{sh}.pkl','wb'))
  print('END')
