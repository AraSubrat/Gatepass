import csv,os,random,collections,urllib.request,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
a={r[1].lower():r[0] for r in csv.reader(open('oidv7-class-descriptions.csv'))}; b={r[1]:r[0] for r in csv.reader(open('class-descriptions-boxable.csv'))}
meta={}
for s in('validation','test'):
  for r in csv.DictReader(open(f'{s}-images-with-rotation.csv')): meta[r['ImageID']]=(s,)
want={'maple leaf':'leaf','autumn':'leaf2','oak':'tree','maple':'leaf3','woody plant':'tree2','gift':'gift','pond':'pond','electrical supply':'plug','ac power plugs and socket outlets':'plug','sand':'sand','gesture':'hand','finger':'hand'}
L=collections.defaultdict(set)
for f in os.listdir('.'):
  if 'imagelabels' in f:
    for r in csv.reader(open(f)):
      for n,w in want.items():
        if r[2]==a.get(n) and r[3] in('1','1.0'): L[w].add(r[0])
bx={'Christmas tree':'xtree','Palm tree':'palm','Maple':'mapleb','Human hand':'handb','Power plugs and sockets':'plugb'}
for s in('validation','test'):
  for r in csv.DictReader(open(f'{s}-annotations-bbox.csv')):
    for n,w in bx.items():
      if r['LabelName']==b.get(n) and r['IsGroupOf']=='0' and (float(r['XMax'])-float(r['XMin']))*(float(r['YMax'])-float(r['YMin']))>.3: L[w].add(r['ImageID'])
random.seed(2); out={w:random.sample(sorted(x),min(18,len(x))) for w,x in L.items()}; print({w:len(x) for w,x in L.items()})
def get(i):
  p=f'img/{i}.jpg'
  if not os.path.exists(p) and i in meta:
    try: open(p,'wb').write(urllib.request.urlopen(f'https://s3.amazonaws.com/open-images-dataset/{meta[i][0]}/{i}.jpg',timeout=20).read())
    except Exception: os.path.exists(p) and os.remove(p)
with ThreadPoolExecutor(24) as ex: list(ex.map(get,{i for v in out.values() for i in v}))
json.dump(out,open('cand5.json','w')); T=110; im=Image.new('RGB',(18*T+60,len(out)*T),'white'); d=ImageDraw.Draw(im)
for y,w in enumerate(sorted(out)):
  d.text((2,y*T+40),w,fill='black',font_size=18)
  for x,i in enumerate(out[w]):
    try: t=Image.open(f'img/{i}.jpg').convert('RGB'); t.thumbnail((T-3,T-3)); im.paste(t,(60+x*T,y*T)); d.text((62+x*T,y*T),str(x),fill='red',font_size=16)
    except Exception: pass
im.save('sheet5.png')
