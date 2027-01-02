"""Mezcla de las pistas 6.3 y 6.3b (Linking sounds). Uso: mix63.py a | mix63.py b. Sin ambiente ni procesado: cortes y volumen.
6.3: numero, 0,5 s, expresion, 0,8 s, frase, 2 s. 6.3b: cada frase y 4,5 s para repetir (mismas tomas de Alice)."""
import sys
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
D=load('D');E=load('E');A=load('A');gD=db(-18-act(D));gE=db(-18-act(E));gA=db(-18-act(A))
cut=lambda x,a,b,g:trim(x[int(a*SR):int(b*SR)])*g
num=[cut(D,a,b,gD) for a,b in [(6.5,7.7),(7.7,8.65),(8.65,9.57),(9.57,10.48)]]
fr=[cut(A,a,b,gA) for a,b in [(0,.87),(3.05,4.23),(6.2,7.65),(9.25,10.56)]]
se=[cut(A,a,b,gA) for a,b in [(.87,3.05),(4.23,6.2),(7.65,9.25),(10.56,13.28)]]
sil=lambda d:np.zeros((int(d*SR),2))
if sys.argv[1]=='a':
    p=[sil(.25),cut(D,0,6.5,gD),sil(1.6)]
    for n,f,s in zip(num,fr,se): p+=[n,sil(.5),f,sil(.8),s,sil(2.0)]
else:
    p=[sil(.25),trim(E)*gE,sil(1.6)]
    for s in se: p+=[s,sil(4.5)]
w=np.concatenate(p);print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(len(w)/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
