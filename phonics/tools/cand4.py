# candidate photos: one big un-occluded box, or positively-labelled images
import csv,collections,json,sys,os,random
from concurrent.futures import ThreadPoolExecutor
import urllib.request
from PIL import Image,ImageDraw
b={r[1]:r[0] for r in csv.reader(open('class-descriptions-boxable.csv'))}
a={r[1].lower():r[0] for r in csv.reader(open('oidv7-class-descriptions.csv'))}
box=dict(frog='Frog',flag='Flag',crab='Crab',drum='Drum',tent='Tent',lamp='Lamp',milk='Milk',belt='Belt',sink='Sink',fish='Goldfish',ship='Boat',duck='Duck',sock='Sock',lock='Padlock',doll='Doll',boat='Canoe',goat='Goat',bird='Sparrow',fork='Fork',book='Book',star='Starfish',tree='Tree')
lab=dict(plug='ac power plugs and sockets',nest='bird nest',hand='hand',ship='ship',lock='padlock',rock='rock',bell='bell',ring='ring',moon='moon',leaf='leaf',tree='tree',star='star',corn='corn on the cob',king='king',wing='wing',fish='fish',bird='bird',milk='milk',sink='sink',flag='flag',boat='boat',belt='belt',book='book',lamp='lamp',sock='sock',drum='drum')
meta={}
for s in('validation','test'):
  for r in csv.DictReader(open(f'{s}-images-with-rotation.csv')): meta[r['ImageID']]=(s,r['Author'],r['Title'],r['OriginalLandingURL'],r['License'],r['Rotation'])
print('nobox',[v for v in box.values() if v not in b]); box={k:v for k,v in box.items() if v in b}
inv={b[v]:k for k,v in box.items()}
per=collections.defaultdict(list);people=set();pp={b[x] for x in('Person','Man','Woman','Boy','Girl','Human face')}
for s in('validation','test'):
  for r in csv.DictReader(open(f'{s}-annotations-bbox.csv')):
    if r['LabelName'] in pp: people.add(r['ImageID'])
    if r['LabelName'] in inv: per[(inv[r['LabelName']],r['ImageID'])].append(r)
C=collections.defaultdict(list)
for (w,i),rs in per.items():
  if len(rs)!=1 or i in people: continue
  r=rs[0]; ar=(float(r['XMax'])-float(r['XMin']))*(float(r['YMax'])-float(r['YMin']))
  if any(r[k]=='1' for k in('IsOccluded','IsTruncated','IsGroupOf','IsDepiction','IsInside')) or not .2<ar<.85: continue
  C[w].append((ar,i,[float(r[k]) for k in('XMin','YMin','XMax','YMax')]))
random.seed(1); out={}
for w,l in C.items(): random.shuffle(l); out[w]=[(i,bb) for _,i,bb in l[:18]]
il={}
for w,n in lab.items():
  if n in a: il[a[n]]=w
  else: print('nolabel',w,n)
L=collections.defaultdict(set)
for f in os.listdir('.'):
  if 'imagelabels' in f:
    for r in csv.reader(open(f)):
      if r[2] in il and r[3] in('1','1.0') and r[0] not in people: L[il[r[2]]].add(r[0])
for w,s in L.items(): s=sorted(s); random.shuffle(s); out[w+('*' if w in out else '')]=[(i,None) for i in s[:18]]
print({w:len(v) for w,v in out.items()})
os.makedirs('img',exist_ok=True)
def get(i):
  p=f'img/{i}.jpg'
  if not os.path.exists(p):
    try:
      d=urllib.request.urlopen(f'https://s3.amazonaws.com/open-images-dataset/{meta[i][0]}/{i}.jpg',timeout=20).read(); open(p,'wb').write(d)
    except Exception as e: return str(e)
ids={i for v in out.values() for i,_ in v if i in meta}
with ThreadPoolExecutor(24) as ex: print(collections.Counter(ex.map(get,ids)))
json.dump(out,open('cand4.json','w')); json.dump({i:meta[i] for i in ids},open('meta4.json','w'))
ws=sorted(out); T=110
for pg in range(0,len(ws),12):
  im=Image.new('RGB',(18*T+60,12*T),'white'); d=ImageDraw.Draw(im)
  for y,w in enumerate(ws[pg:pg+12]):
    d.text((4,y*T+40),w,fill='black',font_size=20)
    for x,(i,_) in enumerate(out[w]):
      try: t=Image.open(f'img/{i}.jpg').convert('RGB'); t.thumbnail((T-3,T-3)); im.paste(t,(60+x*T,y*T)); d.text((62+x*T,y*T),str(x),fill='red',font_size=16)
      except Exception as e: pass
  im.save(f'sheet4_{pg//12}.png')
