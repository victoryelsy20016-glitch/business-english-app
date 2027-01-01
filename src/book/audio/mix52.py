"""Mezcla de la pista 5.2 (A message for Leo). Voces sin procesar: solo recorte de silencios y volumen.
Llamada: dos tonos, clic, sala casi imperceptible (h_bed), papel al tomar nota y clic al colgar."""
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
K='D r1 e1 r2 e2 r3 e3 r4 e4 r5 e5 r6 e6 r7 e7'.split()
V={k:trim(load(k)) for k in K}
V={k:v*db(-18-act(v)) for k,v in V.items()}
N=int(150*SR);voz=np.zeros((N,2));amb=np.zeros((N,2));log=[]
def put(b,x,at): a=int(at*SR);b[a:a+len(x)]+=x
def tono(f,d,lv,a=.02,b=.04):
    t=np.arange(int(d*SR))/SR;y=sum(np.sin(2*np.pi*q*t) for q in f)/len(f)*db(lv);return fade(np.stack([y,y],1),a,b)
def say(k,t): put(voz,V[k],t);e=t+len(V[k])/SR;log.append((k,round(t,2),round(e,2)));return e
def bed(f,lv,a,b,fi=.6,fo=.9):
    x=load(f);x=x[int(.3*SR):-int(.4*SR)];need=int((b-a)*SR)
    assert len(x)>1*SR
    n=int(2*SR);th=np.linspace(0,np.pi/2,n)[:,None];y=x.copy()
    while len(y)<need:y=np.concatenate([y[:-n],y[-n:]*np.cos(th)+x[:n]*np.sin(th),x[n:]])
    put(amb,fade(y[:need]*db(lv-10*np.log10(np.mean(x**2))),fi,fo),a)
RING=lambda t:put(amb,tono([425],1.0,-33),t); CLICK=lambda t:put(amb,tono([1400,2300],.018,-34,.002,.012),t)
def paper(a,b,t,lv=-38):
    x=load('r_paper')[int(a*SR):int(b*SR)];put(amb,fade(x*db(lv-act(x)),.06,.12),t)
t=say('D',.25)+1.6
RING(t);RING(t+2.2);CLICK(t+4.0);s=t+3.9          # dos tonos, descuelgan
t=say('r1',t+4.4);t=say('e1',t+.5);t=say('r2',t+.55);t=say('e2',t+.5)
paper(.75,1.45,t+.02);t=say('r3',t+.65);t=say('e3',t+.5)        # coge papel para apuntar
t=say('r4',t+.7);t=say('e4',t+.5);t=say('r5',t+.7);t=say('e5',t+.4)
t=say('r6',t+.7);t=say('e6',t+.5);t=say('r7',t+.55);t=say('e7',t+.45)
CLICK(t+.4);bed('h_bed',-46,s,t+1.5)
n=int((t+2.0)*SR);w=(voz+amb)[:n]
for l in log:print(*l)
print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(n/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
