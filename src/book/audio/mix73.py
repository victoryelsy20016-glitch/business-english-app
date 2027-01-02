"""Mezcla de las pistas 7.3 y 7.3b (Sounding sympathetic). Uso: mix73.py a | mix73.py b. Sin ambiente ni procesado: cortes y volumen.
Version calida: EX b, 1 b, 2 a, 3 a, 4 b (clave del libro y de la app). Numero, 0,4 s, "A", 0,5 s, frase, 1 s, "B", 0,5 s, frase, 2,5 s.
7.3b: solo las frases calidas y 6 s para repetir."""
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
D,E,F,W=[load(k) for k in ('D73','E73','F73','W73')]
cut=lambda x,a,b:trim(x[int(a*SR):int(b*SR)])*db(-18-act(x))
c=[12.2,13.45,14.35,15.3,16.18,16.92,17.9,18.8,19.5,20.45,21.37,22.2,23.05,23.9,24.7,25.6]
d=[cut(D,a,b) for a,b in zip(c,c[1:])]                                   # numero, A, B de cada frase
fl=[cut(F,a,b) for a,b in zip([0,2.17,3.92,6.04,8.28],[2.17,3.92,6.04,8.28,10])]
wa=[cut(W,a,b) for a,b in zip([0,2.36,4.18,6.3,8.55],[2.36,4.18,6.3,8.55,10.3])]
sil=lambda d:np.zeros((int(d*SR),2))
if sys.argv[1]=='a':
    p=[sil(.25),cut(D,0,12.2),sil(1.6)]
    for i,k in enumerate('bbaab'):
        x,y=(wa[i],fl[i]) if k=='a' else (fl[i],wa[i])
        p+=[d[3*i],sil(.4),d[3*i+1],sil(.5),x,sil(1.0),d[3*i+2],sil(.5),y,sil(2.5)]
else:
    p=[sil(.25),cut(E,0,9),sil(1.6)]
    for s in wa: p+=[s,sil(6.0)]
w=np.concatenate(p);print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(len(w)/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
