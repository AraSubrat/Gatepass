import json
from PIL import Image,ImageOps
c=json.load(open('oi/cand.json'));pg=open('oi/pigs.txt').read().split()
import csv
P=dict(cat=0,dog=11,hen=11,bed=16,bus=9,hat=14,mug=1,box=16,fox=9,jug=16,van=1,pen=14,ant=13,jet=14,bug=0,bag=2,cup=10,sun=7,map=0,egg=12,net=11,fan=2,pot=6,tub=11,bin=13,zip=14,jam=4,hut=4,nut=13,tin=17,tap=1,ox=12)
ids={w:c['yak' if w=='ox' else w][i][0] for w,i in P.items()}; ids['pig']=pg[104]
meta={}
inv={v:k for k,v in ids.items()}
for s in('validation','test'):
  for r in csv.DictReader(open(f'oi/{s}-images-with-rotation.csv')):
    if r['ImageID'] in inv: meta[inv[r['ImageID']]]=[r['Author'],r['Title'],r['OriginalLandingURL'],r['License']]
O='/home/user/Gatepass/phonics/'
for w,i in ids.items():
  im=ImageOps.exif_transpose(Image.open(f'oi/img/{i}.jpg')).convert('RGB'); print(w,im.size,end=' ')
  im.thumbnail((900,900)); im.save(O+f'img/{w}.jpg',quality=80,optimize=True,progressive=True)
json.dump(meta,open(O+'credits.json','w'),ensure_ascii=False,indent=0); print({m[3] for m in meta.values()},len(meta))
