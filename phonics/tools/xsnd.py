# "ks": the tail of "box/ox/six" once voicing stops, found from low-frequency energy
import pickle,numpy as np
from scipy.signal import butter,sosfilt
SR=24000; w={**pickle.load(open('words0.pkl','rb')),**pickle.load(open('words1.pkl','rb'))}; lo=butter(4,500,'low',fs=SR,output='sos')
for n in('box','fox','ox'):
  x=w[n]; e=np.array([np.sqrt(np.mean(sosfilt(lo,x)[i:i+240]**2)) for i in range(0,len(x)-240,240)]); a=np.array([np.sqrt(np.mean(x[i:i+240]**2)) for i in range(0,len(x)-240,240)])
  v=np.where(e>.12*e.max())[0][-1]; y=x[(v+2)*240:].copy(); print(n,len(x)/SR,v*.01,len(y)/SR,(a[v-2:]/a.max()).round(2))
  if n=='box': z=y
z[:120]*=np.linspace(0,1,120); r=np.sqrt(np.mean(np.sort(z**2)[-len(z)//2:])); z*=.09/r; z=np.clip(z,-.95,.95)
o=pickle.load(open('singles.pkl','rb')); o['c.x']=z.astype(np.float32); pickle.dump(o,open('singles.pkl','wb')); print(abs(z).max())
