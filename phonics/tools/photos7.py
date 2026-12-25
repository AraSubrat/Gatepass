import json,csv,sys,os,random,urllib.request
from PIL import Image,ImageOps,ImageDraw
c=json.load(open('oi/cand8.json')); O='/home/user/Gatepass/phonics/'
P={'balloon': ('balloon', 7), 'bathtub': ('bathtub', 12), 'cabbage': ('cabbage', 4), 'cheetah': ('leopard', 6), 'chicken': ('chicken', 14), 'chimney': ('chimney', 0), 'compass': ('compass', 11), 'cupcake': ('cupcake', 9), 'curtain': ('curtain', 0), 'dolphin': ('dolphin', 5), 'giraffe': ('giraffe', 4), 'glasses': ('glasses', 9), 'hamster': ('hamster', 2), 'ladybug': ('ladybug', 10), 'lantern': ('lantern', 4), 'lobster': ('lobster', 10), 'mailbox': ('mailbox', 5), 'ostrich': ('ostrich', 4), 'pancake': ('pancake', 7), 'peacock': ('peacock', 5), 'penguin': ('penguin', 10), 'popcorn': ('popcorn*', 12), 'pretzel': ('pretzel', 2), 'printer': ('printer', 1), 'pumpkin': ('pumpkin', 9), 'raccoon': ('raccoon', 4), 'rainbow': ('rainbow', 16), 'rooster': ('rooster', 3), 'scooter': ('scooter', 7), 'seagull': ('seagull', 0), 'snowman': ('snowman', 2), 'sparrow': ('sparrow', 16), 'sweater': ('sweater', 0), 'toaster': ('toaster', 0), 'trumpet': ('trumpet*', 14), 'volcano': ('volcano', 4)}
P.update({a.split('=')[0]:(a.split('=')[1].rsplit(':',1)[0],int(a.rsplit(':',1)[1])) for a in sys.argv[1:] if '=' in a and ':' in a})
ids={w:c[k][i] for w,(k,i) in P.items()}; ids.update({a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if '=' in a and ':' not in a})
inv={v:k for k,v in ids.items()}; meta=json.load(open(O+'credits.json'))
for s in('validation','test'):
  for r in csv.DictReader(open(f'oi/{s}-images-with-rotation.csv')):
    if r['ImageID'] in inv: meta[inv[r['ImageID']]]=[r['Author'],r['Title'],r['OriginalLandingURL'],r['License']]
print(len(ids),{meta[w][3] for w in ids},set(ids)-set(meta))
sh=Image.new('RGB',(8*200,5*170),'white'); D=ImageDraw.Draw(sh)
for n,(w,i) in enumerate(sorted(ids.items())):
  im=ImageOps.exif_transpose(Image.open(f'oi/img/{i}.jpg')).convert('RGB'); im.thumbnail((900,900)); im.save(O+f'img/{w}.jpg',quality=80,optimize=True,progressive=True)
  sh.paste(ImageOps.fit(im,(196,166)),(n%8*200,n//8*170)); D.text((n%8*200+4,n//8*170+2),w,fill='red',font_size=20)
json.dump(meta,open(O+'credits.json','w'),ensure_ascii=False,indent=0); sh.save('p7.png')
