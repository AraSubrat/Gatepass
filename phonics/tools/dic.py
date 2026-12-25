# common words of 3-8 letters with their pronunciation. Kid words first, then by how common they are
import wordfreq,re,json
from beewords import LEX,OV
KID='''zebra camel panda tiger lion wolf bear deer moose koala lemur otter seal squid shrimp octopus walrus gorilla monkey kangaroo rabbit bunny puppy kitty pony foal calf lamb chick duckling goose swan owl eagle robin raven parrot pigeon beetle spider wasp bee ladybird moth snail worm lizard gecko toad newt salmon tuna
pizza pasta noodle rice curry dosa idli roti naan mango banana papaya guava lemon lime orange cherry berry grapes melon plum peach apple tomato potato onion garlic ginger carrot cheese butter yogurt honey sugar salt sandwich burger soup salad cereal pancake waffle donut candy cookie brownie pudding icecream juice soda milk
red blue green yellow purple orange pink brown black white grey silver golden circle square triangle oval star heart diamond
mama papa mommy daddy grandma grandpa auntie uncle cousin sister brother baby niece nephew family
eye nose mouth ear lip tooth tongue chin cheek neck arm elbow wrist hand finger thumb knee toe ankle belly tummy back shoulder hair
pencil paper eraser ruler crayon marker glue scissors desk chair table bench board chalk teacher lesson homework
ball doll kite swing slide seesaw puzzle robot teddy lego blocks bicycle tricycle scooter skateboard
rain snow storm cloud thunder rainbow sunny windy cloudy foggy summer winter spring autumn river ocean island beach desert jungle forest mountain valley volcano
fairy witch wizard dragon unicorn mermaid pirate knight princess prince giant monster ghost zombie magic treasure castle
happy sad angry silly funny brave scared sleepy hungry thirsty tired bored excited kind mean shy proud lazy quick slow tiny huge
run jump hop skip climb crawl dance sing clap wave kick throw catch swim dive splash giggle laugh whisper shout yell wiggle tickle hug kiss cuddle
bake cake lake make take snake rake gate late plate name game same came tape cape shape brave cave wave face race space place lace
bike like hike time lime dime nine line mine fine shine pine ride hide side wide slide bite kite white ice mice dice rice nice slice five drive hive smile
bone cone phone stone nose rose hose those rope hope home hole mole pole joke smoke woke broke note vote cube tube cute mule huge tune june flute rule
boat coat goat road toad load soap toast coach rain train brain chain nail tail snail mail sail paint wait play day say may way tray stay clay
night light right might fight sight bright flight high sigh knee knock knot know knit wrap write wrong wrist
boy toy joy coin join boil soil point noise voice cow how now brown town down clown crown flower shower tower house mouse loud cloud mouth south round sound ground found
bird girl first shirt skirt dirt third turn burn hurt nurse purse purple fur fern her verb germ corn horn fork storm north short sport car jar star shark park bark dark farm arm barn yarn
buzz fuzz fizz jazz quiz quack quick queen quiet quilt quest yes yak yam yell yo yoyo zap zoo zoom vest crisp lend tulip lily daisy'''.split()
BAD=set('''sex sexy rape raped kill killed killer killing murder drug drugs beer wine vodka whisky drunk gun guns bomb bombs dead death die dies died dying porn nude naked penis anal anus ass bitch bastard damn hell shit fuck fucking fucked crap dick cock pussy cunt tits boobs boob slut whore gay lesbian nazi hitler terror suicide cancer abortion orgasm erotic escort sexual sperm semen vagina condom viagra casino cocaine heroin weed marijuana cigar tobacco smoking virgin breast breasts hooker horny kinky strip stripper lust bloody blood corpse coffin hostage weapon weapons rifle pistol shooting shot shoot victim victims violence violent abuse abused torture slave slaves slavery racist racism nigger fag faggot retard idiot stupid dumb hate hated bullshit piss pissed poop arse wank bugger bdsm milf hentai xxx jihad isis satan devil slay stab stabbed assault alcohol beers wines nipple rectum rectal genital incest molest pimp prostate toxic toxin hiv aids std overdose hang hanged hanging'''.split())
def pron(w): return OV.get(w) or LEX.get(w)
def ok(w): return w.isalpha() and w.isascii() and 3<=len(w)<=8 and w not in BAD and pron(w) and 'ˈ' in pron(w) and re.search('[aeiouy]',w)
L=[w for w in dict.fromkeys(KID) if ok(w)]; K=len(L); L+=[w for w in wordfreq.top_n_list('en',26000) if ok(w) and w not in set(L[:K])]
L=list(dict.fromkeys(L)); json.dump({'kid':K,'words':[[w,pron(w)] for w in L]},open('dic.json','w'),ensure_ascii=False); print(K,len(L),L[K:K+40],L[6000:6020],L[-20:])
