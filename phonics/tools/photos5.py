import json,csv,sys,os,random,urllib.request
from PIL import Image,ImageOps,ImageDraw
c=json.load(open('oi/cand6.json')); O='/home/user/Gatepass/phonics/'
P=dict(beach=('beach',1),bread=('bread',8),broom=('broom',2),brush=('brush',4),chair=('chair',3),clock=('clock*',13),crown=('crown',9),dress=('dress*',0),globe=('globe',5),grape=('grape*',5),horse=('horse',3),house=('house',6),mouse=('mouse',4),peach=('peach',1),plant=('plant*',6),shark=('shark',2),sheep=('sheep',2),shell=('shell',14),shirt=('shirt',13),skate=('skate',7),skunk=('skunk',8),snail=('snail',9),snake=('snake',16),spoon=('spoon*',4),stone=('stone',2),teeth=('teeth',12),train=('train',3),truck=('truck',0),whale=('whale',3),wheel=('wheel',1))
P.update({a.split('=')[0]:(a.split('=')[1].rsplit(':',1)[0],int(a.rsplit(':',1)[1])) for a in sys.argv[1:] if '=' in a and ':' in a})
ids={w:c[k][i] for w,(k,i) in P.items()}; ids.update({a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if '=' in a and ':' not in a})
inv={v:k for k,v in ids.items()}; meta=json.load(open(O+'credits.json'))
for s in('validation','test'):
  for r in csv.DictReader(open(f'oi/{s}-images-with-rotation.csv')):
    if r['ImageID'] in inv: meta[inv[r['ImageID']]]=[r['Author'],r['Title'],r['OriginalLandingURL'],r['License']]
print(len(ids),{meta[w][3] for w in ids},set(ids)-set(meta))
sh=Image.new('RGB',(8*200,4*170),'white'); D=ImageDraw.Draw(sh)
for n,(w,i) in enumerate(sorted(ids.items())):
  im=ImageOps.exif_transpose(Image.open(f'oi/img/{i}.jpg')).convert('RGB'); im.thumbnail((900,900)); im.save(O+f'img/{w}.jpg',quality=80,optimize=True,progressive=True)
  sh.paste(ImageOps.fit(im,(196,166)),(n%8*200,n//8*170)); D.text((n%8*200+4,n//8*170+2),w,fill='red',font_size=20)
json.dump(meta,open(O+'credits.json','w'),ensure_ascii=False,indent=0); sh.save('p5.png')
