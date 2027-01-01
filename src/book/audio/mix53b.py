"""Mezcla de la pista 5.3b (grupos de letras, ejercicio 14). Sin ambiente ni procesado: solo cortes y volumen.
Daniel da la instruccion, 1,6 s, Alice lee los siete grupos con 2 s entre ellos."""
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
sil=lambda d:np.zeros((int(d*SR),2))
p=[sil(.25),trim(D)*gD,sil(1.6)]
for a,b in [(0,2.42),(2.42,7.3),(7.3,11.5),(11.5,12.95),(12.95,13.8),(13.8,15.7),(15.7,16.48)]: p+=[trim(A[int(a*SR):int(b*SR)])*gA,sil(2.0)]
w=np.concatenate(p);print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(len(w)/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
