import csv,os,random,collections,urllib.request,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
a={r[1].lower():r[0] for r in csv.reader(open('oidv7-class-descriptions.csv'))}; b={r[1]:r[0] for r in csv.reader(open('class-descriptions-boxable.csv'))}
meta={}
for s in('validation','test'):
  for r in csv.DictReader(open(f'{s}-images-with-rotation.csv')): meta[r['ImageID']]=s
N=dict(rabbit='Rabbit',basket='Picnic basket',kitten='Cat',carrot='Carrot',parrot='Parrot',pepper='Bell pepper',hammer='Hammer',ladder='Ladder',muffin='Muffin',helmet='Bicycle helmet',pencil='Pencil case',pillow='Pillow',window='Window',monkey='Monkey',turkey='Turkey',spider='Spider',flower='Flower',bottle='Bottle',kettle='Kettle',candle='Candle',turtle='Sea turtle',jacket='Jacket',teapot='Teapot',lizard='Lizard',cookie='Cookie',coffee='Coffee',mirror='Mirror',rocket='Rocket',donkey='Mule')
bx={w:n for w,n in N.items() if n in b}
lb={'kitten':['kitten','tabby cat'],'button':['button'],'butter':['butter'],'magnet':['magnet','horseshoe magnet'],'pencil':['pencil'],'donkey':['donkey','burro'],'bucket':['bucket'],'ticket':['ticket'],'cactus':['cactus'],'tunnel':['tunnel'],'puppet':['puppet','marionette'],'napkin':['napkin','cloth napkin'],'wallet':['wallet'],'sunset':['sunset'],'garden':['garden','flower garden'],'mitten':['mitten','glove'],'zipper':['zipper'],'walnut':['walnut'],'rocket*':['rocket','space shuttle','missile'],'basket*':['basket'],'hammer*':['hammer','claw hammer'],'helmet*':['helmet'],'turtle*':['turtle','tortoise'],'ladder*':['ladder'],'window*':['window'],'kettle*':['kettle'],'pepper*':['bell pepper'],'muffin*':['muffin','cupcake'],'carrot*':['carrot'],'jacket*':['jacket'],'pillow*':['pillow','cushion'],'mirror*':['mirror']}
print('nobox',[v for v in bx.values() if v not in b],'nolabel',[n for v in lb.values() for n in v if n not in a])
people=set(); pp={b[x] for x in('Person','Man','Woman','Boy','Girl','Human face') if x in b}; inv=collections.defaultdict(list)
for w,n in bx.items():
  if n in b: inv[b[n]].append(w)
per=collections.defaultdict(list); L=collections.defaultdict(set)
for s in('validation','test'):
  for r in csv.DictReader(open(f'{s}-annotations-bbox.csv')):
    if r['LabelName'] in pp: people.add(r['ImageID'])
    for w in inv.get(r['LabelName'],()): per[w,r['ImageID']].append(r)
for (w,i),rs in per.items():
  r=rs[0]; ar=(float(r['XMax'])-float(r['XMin']))*(float(r['YMax'])-float(r['YMin']))
  if len(rs)==1 and .22<ar<.9 and not any(r[k]=='1' for k in('IsTruncated','IsGroupOf','IsDepiction','IsInside')) and i not in people: L[w].add(i)
want=collections.defaultdict(list)
for w,ns in lb.items():
  for n in ns:
    if n in a: want[a[n]].append(w)
for f in os.listdir('.'):
  if 'imagelabels' in f:
    for r in csv.reader(open(f)):
      if r[2] in want and r[3] in('1','1.0') and r[0] not in people:
        for w in want[r[2]]: L[w].add(r[0])
random.seed(5); out={w:random.sample(sorted(x),min(18,len(x))) for w,x in sorted(L.items())}; print({w:len(x) for w,x in L.items()})
def get(i):
  p=f'img/{i}.jpg'
  if not os.path.exists(p) and i in meta:
    try: d=urllib.request.urlopen(f'https://s3.amazonaws.com/open-images-dataset/{meta[i]}/{i}.jpg',timeout=20).read(); open(p,'wb').write(d)
    except Exception: pass
with ThreadPoolExecutor(24) as ex: list(ex.map(get,{i for v in out.values() for i in v}))
json.dump(out,open('cand7.json','w')); T=110; ws=sorted(out)
for g in range(0,len(ws),12):
  im=Image.new('RGB',(18*T+60,12*T),'white'); d=ImageDraw.Draw(im)
  for y,w in enumerate(ws[g:g+12]):
    d.text((2,y*T+40),w,fill='black',font_size=18)
    for x,i in enumerate(out[w]):
      try: t=Image.open(f'img/{i}.jpg').convert('RGB'); t.thumbnail((T-3,T-3)); im.paste(t,(60+x*T,y*T)); d.text((62+x*T,y*T),str(x),fill='red',font_size=16)
      except Exception: pass
  im.save(f'sheet7_{g//12}.png')
