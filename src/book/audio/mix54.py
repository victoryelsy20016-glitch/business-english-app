"""Mezcla de las pistas 5.4 y 5.4b (Connected 5: Can we move the call?). Uso: mix54.py D | mix54.py Db (5.4b).
Voces sin procesar: solo recorte de silencios y volumen. Videollamada contada con sonidos: conexion, corte,
imagen congelada, clic de la camara, aviso de bateria y fin de llamada. Sala h_bed casi imperceptible."""
import sys
DD=sys.argv[1] if len(sys.argv)>1 else 'D'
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
R={k:load(k) for k in [DD]+[f'{c}{i}' for c in 'HL' for i in range(1,12)]}
G={k:db(-18-act(x)) for k,x in R.items()}
V={k:trim(x)*G[k] for k,x in R.items()}
def part(k,a,b,n): V[n]=trim(R[k][int(a*SR):int(b*SR)])*G[k]
part('H1',0,1.6,'H1a');part('H1',1.6,5.04,'H1b');part('L2',0,2.1,'L2a');part('L2',2.1,2.96,'L2b');part('H10',0,2.25,'H10a');part('H10',2.25,5.2,'H10b')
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
CLICK=lambda t:put(amb,tono([1400,2300],.018,-34,.002,.012),t)
def glitch(t,lv=-31):
    for j,w in enumerate([.07,.07,.05,.05]): put(amb,fade(ch[int(.12*SR):int((.12+w)*SR)],.004,.01)*db(lv-2*j),t+j*.11)
def bateria(t): put(amb,tono([880],.11,-31,.01,.05),t);put(amb,tono([660],.16,-31,.01,.08),t+.17)
t=say(DD,.25)+1.6
s=t;put(amb,fade(ch,.01,.05)*db(-27),t+.3)
t=say('H1a',t+2.4);glitch(t+.15);t=say('H1b',t+.75)          # se corta
t=say('L1',t+.5);a=t+.5;glitch(a+.5,-34);t=say('H2',a)        # imagen congelada
t=say('L2a',t+.45);CLICK(t+.3);t=say('L2b',t+.75);t=say('H3',t+.45)   # apaga la camara
t=say('L3',t+.45);t=say('H4',t+.5);t=say('L4',t+.45);t=say('H5',t+.5)
t=say('L5',t+.45);t=say('H6',t+.45);t=say('L6',t+.4);t=say('H7',t+.5)
t=say('L7',t+.55);t=say('H8',t+.5);t=say('L8',t+.55);t=say('H9',t+.5);t=say('L9',t+.5)
t=say('H10a',t+.45);bateria(t+.25);t=say('H10b',t+.85)        # bateria baja
t=say('L10',t+.3);t=say('H11',t+.35);t=say('L11',t+.5)
bateria(t+.35);CLICK(t+.95);bed('h_bed',-46,s,t+1.3)          # se apaga
n=int((t+2.0)*SR);w=(voz+amb)[:n]
for l in log:print(*l)
print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(n/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
