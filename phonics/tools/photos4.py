import json,csv
from PIL import Image,ImageOps,ImageDraw
c=json.load(open('oi/cand4.json')); d=json.load(open('oi/cand5.json')); O='/home/user/Gatepass/phonics/'
P={'bell':('bell',5),'belt':('belt',1),'bird':('bird',0),'boat':('boat',3),'book':('book',4),'corn':('corn',0),'crab':('crab',5),'doll':('doll',1),'drum':('drum',13),'duck':('duck',17),'fish':('fish',9),'flag':('flag*',13),'fork':('fork',5),'frog':('frog',3),'goat':('goat',5),'lamp':('lamp',0),'lock':('lock',16),'milk':('milk',8),'moon':('moon',12),'nest':('nest',3),'ring':('ring',7),'ship':('ship',9),'sink':('sink',0),'sock':('sock*',1),'star':('star*',4),'tent':('tent',1)}
ids={w:c[k][i][0] for w,(k,i) in P.items()}; ids.update(leaf=d['leaf'][13],tree=d['leaf3'][17],plug=d['plugb'][11])
inv={v:k for k,v in ids.items()}; meta=json.load(open(O+'credits.json'))
for s in('validation','test'):
  for r in csv.DictReader(open(f'oi/{s}-images-with-rotation.csv')):
    if r['ImageID'] in inv: meta[inv[r['ImageID']]]=[r['Author'],r['Title'],r['OriginalLandingURL'],r['License']]
assert set(ids)<=set(meta); print(len(ids),{meta[w][3] for w in ids})
sh=Image.new('RGB',(8*200,4*170),'white'); D=ImageDraw.Draw(sh)
for n,(w,i) in enumerate(sorted(ids.items())):
  im=ImageOps.exif_transpose(Image.open(f'oi/img/{i}.jpg')).convert('RGB'); im.thumbnail((900,900)); im.save(O+f'img/{w}.jpg',quality=80,optimize=True,progressive=True)
  t=ImageOps.fit(im,(196,166)); sh.paste(t,(n%8*200,n//8*170)); D.text((n%8*200+4,n//8*170+2),w,fill='red',font_size=20)
json.dump(meta,open(O+'credits.json','w'),ensure_ascii=False,indent=0); sh.save('p4.png')
