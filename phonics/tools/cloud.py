import csv,os,random,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
os.chdir('oi'); a={r[1].lower():r[0] for r in csv.reader(open('oidv7-class-descriptions.csv'))}
meta={r['ImageID']:s for s in('validation','test') for r in csv.DictReader(open(f'{s}-images-with-rotation.csv'))}
L={}; 
for f in os.listdir('.'):
  if 'imagelabels' in f:
    for r in csv.reader(open(f)):
      if r[3] in('1','1.0'): L.setdefault(r[0],set()).add(r[2])
good=[i for i,s in L.items() if a['cumulus'] in s]; good.sort(key=lambda i:(len(L[i]),i)); print(len(good)); g=good[:36]
def get(i):
  if not os.path.exists(f'img/{i}.jpg'):
    try: d=urllib.request.urlopen(f'https://s3.amazonaws.com/open-images-dataset/{meta[i]}/{i}.jpg',timeout=20).read(); open(f'img/{i}.jpg','wb').write(d)
    except Exception: pass
list(ThreadPoolExecutor(16).map(get,g)); im=Image.new('RGB',(12*150,3*130)); d=ImageDraw.Draw(im)
for n,i in enumerate(g):
  try: t=Image.open(f'img/{i}.jpg').convert('RGB'); t.thumbnail((148,128)); im.paste(t,(n%12*150,n//12*130)); d.text((n%12*150,n//12*130),str(n),fill='red',font_size=22)
  except Exception: pass
im.save('../cl.png'); open('../cl.txt','w').write(' '.join(g))
