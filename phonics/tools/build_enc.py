import subprocess,numpy as np
def rt(x):
  m=subprocess.run('ffmpeg -v error -f f32le -ar 24000 -ac 1 -i - -c:a libmp3lame -b:a 40k -write_xing 0 -f mp3 -'.split(),input=np.concatenate([x,np.zeros(720)]).astype('<f4').tobytes(),capture_output=True).stdout
  return np.frombuffer(subprocess.run('ffmpeg -v error -f mp3 -i - -f f32le -ar 24000 -ac 1 -'.split(),input=m,capture_output=True).stdout,'<f4')
