"""Mezcla de la pista 5.1 (Four short calls). Voces sin procesar: solo recorte de silencios y volumen.
La llamada se cuenta con sonidos: conexion, congelacion, tono, pitido y cafe. Tonos sintetizados aqui."""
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
V={k:trim(load(k)) for k in '1a 1b 1c 1d 1e 2a 2b 3a 3b 3c 3d 4a 4b 4c 4d'.split()}
V={k:v*db(-18-act(v)) for k,v in V.items()}
D=load('D');gD=db(-18-act(D));cut=lambda a,b:trim(D[int(a*SR):int(b*SR)])*gD
V.update(intro=cut(0,13.4),c1=cut(13.5,14.85),c2=cut(14.95,16.3),c3=cut(16.35,17.8),c4=cut(17.85,19.1))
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
ch=load('h_chime2');ch=ch/np.abs(ch).max()
RING=lambda t:put(amb,tono([425],1.0,-33),t); CLICK=lambda t:put(amb,tono([1400,2300],.018,-34,.002,.012),t)
t=say('intro',.25)+1.6
# 1 videollamada que se congela
t=say('c1',t)+.8;s=t;put(amb,fade(ch,.01,.05)*db(-27),t+.3);t+=2.0
for j,w in enumerate([.07,.07,.05,.05]): put(amb,fade(ch[int(.12*SR):int((.12+w)*SR)],.004,.01)*db(-31-2*j),t+j*.11)   # tartamudeo digital
t=say('1a',t+.9)+.5;put(amb,fade(ch[:int(.7*SR)],.01,.2)*db(-33),t);t=say('1b',t+.75)
t=say('1c',t+.55);t=say('1d',t+.55);t=say('1e',t+.55);bed('h_bed',-46,s,t+1.3);t+=2.2
# 2 contestador
t=say('c2',t)+.9;RING(t);RING(t+2.2);CLICK(t+4.0);t=say('2a',t+4.35)+.4;put(amb,tono([1000],.55,-27),t);t=say('2b',t+1.05)+.35;CLICK(t);t+=1.9
# 3 cafe ruidoso
t=say('c3',t)+.8;s=t;t=say('3a',t+1.6);t=say('3b',t+.55);t=say('3c',t+.45);t=say('3d',t+.5);CLICK(t+.3);bed('cafe',-37,s,t+1.5,.7,1.1);t+=2.4
# 4 diferencia horaria
t=say('c4',t)+.9;RING(t);CLICK(t+1.7);s=t+1.6;t=say('4a',t+2.1);t=say('4b',t+.5);t=say('4c',t+.45);t=say('4d',t+.5);CLICK(t+.35);bed('h_bed',-46,s,t+1.4)
n=int((t+2.0)*SR);w=(voz+amb)[:n]
for l in log:print(*l)
print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(n/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
