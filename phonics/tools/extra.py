# single consonants, whole words (cards + tricky words the letter rules get wrong) and phrases
import pickle,sherpa_onnx,re,sys; from core import *
D='sherpa-onnx-whisper-base.en/base.en-'
W=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
def asr(x):
  s=W.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(8000),x,np.zeros(8000)]).astype(np.float32)); W.decode_stream(s); return re.sub('[^a-z ]','',s.result.text.lower()).strip()
CARD='cat kˈat|hat hˈat|bag bˈaɡ|map mˈap|van vˈan|fan fˈan|jam dʒˈam|tap tˈap|ant ˈant|pig pˈɪɡ|bin bˈɪn|zip zˈɪp|tin tˈɪn|dog dˈɒɡ|pot pˈɒt|box bˈɒks|fox fˈɒks|ox ˈɒks|hen hˈɛn|bed bˈɛd|pen pˈɛn|jet dʒˈɛt|net nˈɛt|egg ˈɛɡ|sun sˈʌn|bus bˈʌs|cup kˈʌp|mug mˈʌɡ|bug bˈʌɡ|jug dʒˈʌɡ|tub tˈʌb|hut hˈʌt|nut nˈʌt'
TR='the ðə|this ðˈɪs|that ðˈat|then ðˈɛn|them ðˈɛm|with wˈɪð|he hˈiː|she ʃˈiː|me mˈiː|we wˈiː|be bˈiː|go ɡˈəʊ|no nˈəʊ|so sˈəʊ|to tˈuː|do dˈuː|you jˈuː|my mˈaɪ|by bˈaɪ|fly flˈaɪ|sky skˈaɪ|cry kɹˈaɪ|cow kˈaʊ|now nˈaʊ|how hˈaʊ|wow wˈaʊ|bow bˈəʊ|boy bˈɔɪ|toy tˈɔɪ|joy dʒˈɔɪ|day dˈeɪ|say sˈeɪ|may mˈeɪ|way wˈeɪ|play plˈeɪ|was wˈɒz|are ˈɑː|one wˈʌn|two tˈuː|all ˈɔːl|ball bˈɔːl|call kˈɔːl|tall tˈɔːl|wall wˈɔːl|of ˈɒv|as ˈaz|is ˈɪz|his hˈɪz|has hˈaz|put pˈʊt|pull pˈʊl|push pˈʊʃ|book bˈʊk|look lˈʊk|cook kˈʊk|good ɡˈʊd|foot fˈʊt|cake kˈeɪk|make mˈeɪk|name nˈeɪm|game ɡˈeɪm|bike bˈaɪk|like lˈaɪk|five fˈaɪv|nine nˈaɪn|home hˈəʊm|nose nˈəʊz|love lˈʌv|baby bˈeɪbi|mummy mˈʌmi|daddy dˈadi|happy hˈapi|and ˈand|hand hˈand|frog fɹˈɒɡ|milk mˈɪlk|jump dʒˈʌmp|flag flˈaɡ|star stˈɑː|tree tɹˈiː|nest nˈɛst|lamp lˈamp|drum dɹˈʌm|crab kɹˈab|clap klˈap|stop stˈɒp|spoon spˈuːn|duck dˈʌk|snail snˈeɪl|rain ɹˈeɪn|train tɹˈeɪn|tail tˈeɪl|boat bˈəʊt|goat ɡˈəʊt|coat kˈəʊt|sea sˈiː|tea tˈiː|eat ˈiːt|pie pˈaɪ|eye ˈaɪ|bird bˈɜːd|girl ɡˈɜːl|water wˈɔːtə|apple ˈapəl|hello həlˈəʊ|bear bˈeə|hair hˈeə|snow snˈəʊ|blue blˈuː|red ɹˈɛd|black blˈak|pink pˈɪŋk|swim swˈɪm|sing sˈɪŋ|kiss kˈɪs|dad dˈad|mum mˈʌm'
C='b k d f ɡ h dʒ l m n p ɹ s t v w j z ʃ tʃ θ kw'.split(); CK='b k d f g h j l m n p r s t v w y z sh ch th qu'.split()
PH={'_make':('kan juː mˈeɪk',','),'_well':('wˌɛl dˈʌn',"!"),'_yes':('jˈɛs',"!"),'_did':('juː dˈɪd ɪt',"!"),'_great':('ɡɹˈeɪt',"!"),'_wow':('wˈaʊ',"!")}
out={}
import random
part=sys.argv[1]
if part=='w':
  ws=[q.split(' ') for q in (CARD+'|'+TR).split('|')]; card={q.split(' ')[0] for q in CARD.split('|')}
  SAME=dict(two=['to','too'],to=['too','two'],tea=['t','tee'],sea=['see','c'],eye=['i'],be=['b','bee'],no=['know'],so=['sew'],by=['bye','buy'],tail=['tale'],red=['read'],ant=['aunt'],hair=['hare'],way=['weigh'],one=['won'],you=['u'],are=['r','ah'],mum=['mom'],blue=['blew'],bow=['beau'],mummy=['mommy'],call=['cool'])
  todo=ws
  for t in range(4):
    if t: todo=[q for q in ws if not out[q[0]][0]]
    random.Random(t).shuffle(todo)
    for k in range(0,len(todo),4):
      g=todo[k:k+4]
      for (n,p),(w,a,b) in zip(g,synl([q[1] for q in g],ls=[1.25,1.35,1.15,1.45][t])):
        x=cut(w,a,b); h=asr(x); ok=h==n or h in SAME.get(n,[])
        if n not in out or ok: out[n]=(ok,h if ok or n not in out else h,x)
  print('misheard:',{n:v[1] for n,v in out.items() if not v[0]})
else:
  for i,(k,p) in enumerate(zip(CK,C)):
    g=synl([p+'ə',p+'ə',p+'ə'],ls=1.2); xs=[cut(*q) for q in g]; x=sorted(xs,key=len)[1]
    hard=k in 'b k d g p t j ch'.split(); n=int((.3 if hard else .4)*SR)
    if len(x)>n: x=x[:n].copy(); f=int(.09*SR); x[-f:]*=np.linspace(1,0,f)**1.5
    out[k]=(1,'',x); print(k,round(len(x)/SR,2),end=' ')
  w,a,b=synl(['ˈɒks'])[0]
  for ks,p in(('x','kˈɪks'),('ng','sˈɪŋ')): # keep only the ending
    ids=synl([p[:-2]+p[-2:]] if ks=='x' else [p],ls=1.5)[0]; w,a,b=ids; x=cut(w,a,b); out[ks]=(1,'',x)
  for k,(p,e) in PH.items():
    w,a,b=synl([p],sep=e+' ',ls=1.1)[0]; x=cut(w,a,b); out[k]=(1,asr(x),x); print(k,out[k][1],round(len(x)/SR,2))
pickle.dump({k:v[2].astype(np.float32) for k,v in out.items()},open(f'bank/_{part}.pkl','wb'))
