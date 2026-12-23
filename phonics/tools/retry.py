import gen,lib,pickle,glob,sys,os
from core2 import *
n=int(sys.argv[1]); fs=sorted(glob.glob('bank/*.pkl')); B={f:pickle.load(open(f,'rb')) for f in fs}
job=[]
for f in fs:
  o=os.path.basename(f)[:-4]; o='' if o=='0' else o
  for it in gen.items(o):
    if B[f][it[0]][0]>10 and it[3][-1:]!=[''] and it[0][-1]!='.': job.append((f,it))
job=job[n::4]; out={}
for t,(sp,vo,pre) in enumerate([(.66,'heart','ˈiːzi. '),(.78,dict(heart=.7,emma=.3),'ˈiːzi. '),(.74,dict(heart=.7,bella=.3),'jˈɛs. '),(.9,'heart','jˈɛs. ')]):
  todo=[j for j in job if min(B[j[0]][j[1][0]][0],out.get((j[0],j[1][0]),(99,))[0])>8]
  for k in range(0,len(todo),4):
    g=todo[k:k+4]
    for (f,(key,ph,v,u)),q in zip(g,synl([j[1][1] for j in g],voice=vo,pre=pre,sep='. — ',speed=sp)):
      x=cut(*q,rel=.02 if 'f' in u or 'θ' in u else .035); s,fm=gen.judge(x,v,u)
      if s<min(B[f][key][0],out.get((f,key),(99,))[0]): out[(f,key)]=(s,fm,x.astype(np.float32))
print(n,len(job),'improved',len(out),'still >13',sum(min(B[f][i[0]][0],out.get((f,i[0]),(99,))[0])>13 for f,i in job)); pickle.dump(out,open(f'retry_{n}.pkl','wb'))
