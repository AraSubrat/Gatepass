# makes the public website in a folder: python3 tools/build_web.py OUT   (needs Pillow). Puts nothing online.
import sys,os,shutil,json,hashlib,re,glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=os.path.abspath(sys.argv[1])
if os.path.exists(O) and os.listdir(O) and not os.path.exists(O+'/files.json'): sys.exit('That folder holds something else.')
shutil.rmtree(O,ignore_errors=True); os.makedirs(O+'/img'); shutil.copytree(R+'/snd',O+'/snd')
def webp(f): im=Image.open(f).convert('RGB'); im.thumbnail((800,800)); im.save(O+'/img/'+os.path.basename(f)[:-3]+'webp',quality=74,method=6)
with ThreadPoolExecutor(4) as t: list(t.map(webp,glob.glob(R+'/img/*.jpg')))
for f in glob.glob(R+'/web/*'):
  if not f.endswith('sw.js'): shutil.copy(f,O)
shutil.copy(R+'/credits.json',O)
s=open(R+'/index.html').read()
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('`img/${w}.jpg`','`img/${w}.webp`')
s,n=re.subn(r'<meta name="claude:search"[^>]*>','<meta name="description" content="A free phonics game for young children. Drag letters under a photo and hear the sounds join into a word.">',s); assert n==1
r('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&display=swap">','''<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' data: blob:; object-src 'none'; base-uri 'none'; form-action 'none'">
<link rel="stylesheet" href="font.css"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-180.png"><meta name="apple-mobile-web-app-title" content="Letter box"><meta name="theme-color" content="#ffd04a"><script>window.SITE=1</script>''')
open(O+'/index.html','w').write(s)
F={}
for d,_,fs in os.walk(O):
  for f in fs: p=os.path.join(d,f); F[os.path.relpath(p,O).replace(os.sep,'/')]=hashlib.sha256(open(p,'rb').read()).hexdigest()[:10]
json.dump(F,open(O+'/files.json','w')); w=open(R+'/web/sw.js').read()
F2={**F,'files.json':hashlib.sha256(json.dumps(F).encode()).hexdigest()[:10]}
SH=[p for p in F2 if '/' not in p]+['snd/index.json']
open(O+'/sw.js','w').write(w.replace('/*FILES*/{}',json.dumps(F2)).replace('/*SHELL*/[]',json.dumps(SH)))
print(len(F2),'files',round(sum(os.path.getsize(os.path.join(d,f)) for d,_,fs in os.walk(O) for f in fs)/1e6,1),'MB; img',round(sum(map(os.path.getsize,glob.glob(O+'/img/*')))/1e6,1))
