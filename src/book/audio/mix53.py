"""Mezcla de la pista 5.3 (Numbers, dates and spelling). Sin ambiente ni procesado: solo cortes y volumen.
Daniel dice el numero, 0,5 s, Alice dice la respuesta, 2 s para marcar."""
import subprocess,numpy as np
SR=44100; db=lambda x:10**(x/20)
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'raw/{f}.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(float)
def act(x):
    h=441;e=np.array([np.mean(x[i:i+h]**2) for i in range(0,len(x)-h,h)]);d=10*np.log10(e+1e-12);return 10*np.log10(e[d>np.percentile(d,95)-20].mean())
def fade(x,a,b):
    x=x.copy();n=int(a*SR);m=int(b*SR);x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
def trim(x,pad=.04):
    p=act(x);h=221;e=np.array([10*np.log10(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)]);i=np.where(e>p-36)[0]
    return fade(x[max(0,i[0]*h-int(pad*SR)):min(len(x),(i[-1]+1)*h+int(pad*SR))],.008,.008)
D=load('D');A=load('A');gD=db(-18-act(D));gA=db(-18-act(A))
cut=lambda x,a,b,g:trim(x[int(a*SR):int(b*SR)])*g
num=[cut(D,a,b,gD) for a,b in [(7.75,9.0),(9.0,10.0),(10.0,10.95),(10.95,11.9),(11.9,12.85),(12.85,13.76)]]
res=[cut(A,a,b,gA) for a,b in [(0,.87),(.87,2.15),(2.15,3.75),(3.75,7.25),(7.25,9.14),(9.14,10)]]
sil=lambda d:np.zeros((int(d*SR),2))
p=[sil(.25),cut(D,0,7.77,gD),sil(1.6)]
for n,r in zip(num,res): p+=[n,sil(.5),r,sil(2.0)]
w=np.concatenate(p);print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(len(w)/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
