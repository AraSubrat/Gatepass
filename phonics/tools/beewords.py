R="""said|Spoke some words.|Dad said good night.
they|More than one person.|I hope they come to my party.
what|A word for asking about something.|Tell me what you want.
many|A lot of things.|There are many stars in the sky.
walk|To go on foot, slower than running.|We walk to the park.
once|One time only.|We went to the zoo once.
does|Another word for do, used with he, she or it.|How does a fish sleep?
water|The clear drink that comes from rain and rivers.|I drink water when I am thirsty.
again|One more time.|Please read the story again.
night|The dark time, when we sleep.|The moon shines at night.
eight|The number after seven.|A spider has eight legs.
could|Was able to.|I wish I could fly.
laugh|The happy sound you make when something is funny.|Your jokes make me laugh.
little|Small, not big.|A little mouse ran past.
mother|A woman who has a child.|The kitten ran to its mother.
father|A man who has a child.|My father cooks dinner.
friend|Someone you like and play with.|My friend came to play.
school|The place where children go to learn.|We read books at school.
people|Men, women and children.|Many people were on the bus.
please|A kind word for asking.|May I have some juice, please?
animal|A living thing, such as a dog, a fish or a bird.|The elephant is a very big animal.
always|Every time.|I always brush my teeth.
answer|What you give back to a question.|Do you know the answer?
because|A word that tells you why.|I am happy because it is sunny.
birthday|The day you were born, and the same day every year.|I got a cake on my birthday."""
C="""island|Land with water all around it.|We sailed to a small island.
castle|A big old stone building where kings and queens lived.|The queen lives in a castle.
honest|Telling the truth.|Be honest and tell me the truth.
tongue|The soft part in your mouth that you taste with.|I licked the ice cream with my tongue.
special|Not like the others, and very good.|Today is a special day.
strange|Odd, or hard to explain.|I heard a strange noise.
machine|A thing with parts that does a job for us.|The washing machine is full.
weather|Sun, rain, wind or snow outside.|The weather is hot today.
library|A place full of books you can borrow.|We borrow books from the library.
believe|To think that something is true.|I believe you can do it.
science|Finding out how the world works.|We grew a plant in science class.
biscuit|A small, flat, crunchy snack.|I dipped my biscuit in milk.
rhythm|A steady beat in music.|Clap to the rhythm of the song.
mountain|Very high land, taller than a hill.|There is snow on top of the mountain.
question|Something you ask.|May I ask you a question?
surprise|Something you did not expect.|The party was a surprise.
treasure|Gold, gems or other precious things.|The pirates hid their treasure.
elephant|A big grey animal with a trunk.|The elephant sprayed water with its trunk.
dinosaur|A huge animal that lived long, long ago.|The dinosaur had very sharp teeth.
calendar|A chart of the days and months.|We marked the day on the calendar.
tomorrow|The day after today.|We will go to the beach tomorrow.
different|Not the same.|My socks are two different colours.
beautiful|Very pretty to look at.|What a beautiful rainbow!
chocolate|A sweet, brown treat.|I like chocolate cake.
necessary|Something you really need.|A coat is necessary in the snow."""
B1=[l.split('|') for l in R.split('\n')]; B2=[l.split('|') for l in C.split('\n')]
import re
def norm(t): return re.sub('[^a-z0-9 ]','',t.lower()).split()
for w,m,s in B1+B2: assert norm(s).count(w)==1 and w not in norm(m),w
assert len(B1)==len(B2)==25
LEX={}
for l in open('/tmp/claude-0/s/794459754405/scratchpad/kk/kokoro-multi-lang-v1_0/lexicon-us-en.txt',encoding='utf8'):
  a,_,b=l.rstrip('\n').partition(' '); LEX.setdefault(a,b.replace(' ',''))
OV=dict(lives='lˈɪvz',lived='lˈɪvd',a='ɐ',an='ən',the='ðə',to='tə',of='ʌv',**{'and':'ænd','for':'fɔɹ','that':'ðæt','colours':'kˈʌləɹz','grey':'ɡɹˈA','chocolate':'tʃˈɔklət','different':'dˈɪfɹənt','biscuit':'bˈɪskɪt','dinosaur':'dˈInəsˌɔɹ','calendar':'kˈæləndəɹ','library':'lˈIbɹˌɛɹi','necessary':'nˈɛsəsˌɛɹi','said':'sˈɛd','they':'ðˈA','what':'wˈʌt','does':'dˈʌz','could':'kˈʊd','because':'bəkˈʌz','many':'mˈɛni','again':'əɡˈɛn'})
def g2p(t):
  o=''
  T=re.findall(r"[A-Za-z]+|[,.!?]",t)
  for i,x in enumerate(T):
    if not x.isalpha(): o+=x+' '; continue
    q=x.lower(); p=OV.get(q) or LEX[q]
    if q=='the' and i+1<len(T) and T[i+1][0].lower() in 'aeiou': p='ði'
    if q=='to' and i+1<len(T) and not T[i+1].isalpha(): p='tˈu'
    o+=('' if not o or o[-1]==' ' else ' ')+p
  return o.strip()
if __name__=='__main__':
  for w,m,s in B1+B2: print(w,g2p(w),'|',g2p(m),'|',g2p(s))
