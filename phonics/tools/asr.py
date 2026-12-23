import sherpa_onnx,re,numpy as np
D='/tmp/claude-0/s/794459754405/scratchpad/sherpa-onnx-whisper-base.en/base.en-'
W=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
HOM=[set(s.split()) for s in 'two to too|tea tee t|sea see c|eye i|be b bee|no know|so sew|by bye buy|tail tale|red read|ant aunt|hair hare|way weigh|one won 1|you u|are r|mum mom|blue blew|bow beau|mummy mommy|sun son|bus buss|bear bare|the thee|10 ten|6 six|9 nine|5 five|2 two|call cole|eight 8|web webb|jean gene|which witch'.split('|')]
def asr(x,SR=24000):
  s=W.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(8000),x,np.zeros(8000)]).astype(np.float32)); W.decode_stream(s); return re.sub('[^a-z0-9 ]','',s.result.text.lower()).strip()
def same(n,h): return n==h or any(n in s and h in s for s in HOM)
def dd(h):
  p=h.split(); return p[0] if p and len(set(p))==1 else h
