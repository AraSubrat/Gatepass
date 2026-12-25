import json,csv,sys,os,random,urllib.request
from PIL import Image,ImageOps,ImageDraw
c=json.load(open('oi/cand7.json')); O='/home/user/Gatepass/phonics/'
P={'rabbit': ('rabbit', 3), 'rocket': ('rocket*', 1), 'basket': ('basket', 3), 'kitten': ('kitten', 12), 'carrot': ('carrot*', 3), 'parrot': ('parrot', 6), 'pepper': ('pepper', 4), 'ladder': ('ladder', 2), 'muffin': ('muffin', 5), 'helmet': ('helmet', 10), 'pencil': ('pencil', 10), 'pillow': ('pillow*', 12), 'window': ('window*', 12), 'monkey': ('monkey', 15), 'donkey': ('donkey', 7), 'turkey': ('turkey', 7), 'spider': ('spider', 13), 'flower': ('flower', 9), 'bottle': ('bottle', 8), 'candle': ('candle', 4), 'turtle': ('turtle*', 4), 'jacket': ('jacket', 4), 'bucket': ('bucket', 12), 'cactus': ('cactus', 3), 'teapot': ('teapot', 6), 'lizard': ('lizard', 10), 'tunnel': ('tunnel', 5), 'puppet': ('puppet', 0), 'wallet': ('wallet', 2), 'sunset': ('sunset', 10), 'cookie': ('cookie', 2), 'coffee': ('coffee', 7), 'garden': ('garden', 3), 'mirror': ('mirror', 5), 'mitten': ('mitten', 10), 'zipper': ('zipper', 4), 'walnut': ('walnut', 13)}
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
json.dump(meta,open(O+'credits.json','w'),ensure_ascii=False,indent=0); sh.save('p6.png')
