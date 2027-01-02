"""Mezcla de las pistas 6.4, 6.4b (Lost in Busan) y R2 (buzon de voz de Ji-woo). Uso: mix64.py D | Db | DR.
Voces sin procesar: solo recorte de silencios y volumen. Publico muy bajo en la feria, algo mas en el cafe; vibracion del movil sintetizada.
H3b: "Only you, Leo" con el "Leo" de la toma H11 de la 5.4, porque en la toma original sonaba "Mio"."""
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
DD=sys.argv[1]
R={k:load(k) for k in [DD]+(['JR'] if DD=='DR' else 'H1 L1 H2 L2 H3b L3 H4 L4 J1 L5 J2 H56 L6 L7 J3 L8'.split())}
G={k:db(-18-act(x)) for k,x in R.items()}
V={k:trim(x)*G[k] for k,x in R.items()}
if DD!='DR':
    for n,a,b in (('H5',0,.66),('H6',.66,5.28)): V[n]=trim(R['H56'][int(a*SR):int(b*SR)])*G['H56']
N=int(200*SR);voz=np.zeros((N,2));amb=np.zeros((N,2));log=[]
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
CLICK=lambda t:put(amb,tono([1400,2300],.018,-34,.002,.012),t)
def vibra(t):
    for j in (0,.75): put(amb,tono([155,310,465],.42,-33,.03,.05),t+j)
t=say(DD,.25)+1.6
if DD=='DR':
    s=t;put(amb,tono([1000],.55,-27),t+.2);t=say('JR',t+1.1);CLICK(t+.35);bed('h_bed',-46,s,t+1.3,.3,.8)
else:
    s=t;t=say('H1',t+.9)                       # stand de la feria
    for k,g in (('L1',.5),('H2',.35),('L2',.5),('H3b',.5),('L3',.5),('H4',.5)): t=say(k,t+g)
    bed('cafe',-44,s,t+1.3,.9,1.2)
    s=t+1.0;t=say('L4',t+2.3)                  # en el cafe: la entrevista
    for k,g in (('J1',.55),('L5',.5),('J2',.5)): t=say(k,t+g)
    t=say('H5',t+2.0)                          # despues de la entrevista
    for k,g in (('L6',.5),('H6',.35),('L7',.5)): t=say(k,t+g)
    vibra(t+.9);t=say('J3',t+2.6);t=say('L8',t+.6)   # Ji-woo vuelve con el telefono
    bed('cafe',-40,s,t+1.6,1.2,1.2)
n=int((t+2.0)*SR);w=(voz+amb)[:n]
for l in log:print(*l)
print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(n/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
