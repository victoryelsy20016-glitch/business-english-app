"""Mezcla de la pista 7.1 (Three complaints). Voces sin procesar: solo recorte de silencios y volumen.
Daniel anuncia cada llamada en silencio; tono, descolgar y colgar sintetizados; sala h_bed casi imperceptible.
Los agentes hacen una pausa mientras consultan el pedido (a1 y a2 cortadas en dos). 3 s para escribir."""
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
R={k:load(k) for k in 'D c1 a1 c2 a2 c3 a3'.split()}
G={k:db(-18-act(x)) for k,x in R.items()}
V={k:trim(R[k])*G[k] for k in ('c1','c2','c3','a3')}
cut=lambda k,a,b:trim(R[k][int(a*SR):int(b*SR)])*G[k]
V.update(intro=cut('D',0,8.75),n1=cut('D',8.75,10),n2=cut('D',10,11.15),n3=cut('D',11.15,12.9),
         a1a=cut('a1',0,4.05),a1b=cut('a1',4.05,13),a2a=cut('a2',0,3.7),a2b=cut('a2',3.7,13))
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
t=say('intro',.25)+1.6
for n,seq in (('n1',(('c1',0),('a1a',.5),('a1b',1.9))),('n2',(('c2',0),('a2a',.5),('a2b',1.7))),('n3',(('c3',0),('a3',.55)))):
    t=say(n,t)+.9;RING(t);CLICK(t+1.7);s=t+1.6;t+=2.3
    for k,g in seq: t=say(k,t+g)
    CLICK(t+.4);bed('h_bed',-46,s,t+1.2,.4,.8);t+=3.0
t-=1.8
n=int((t+2.0)*SR);w=(voz+amb)[:n]
for l in log:print(*l)
print('pico',round(20*np.log10(np.abs(w).max()),1),'dur',round(n/SR,1))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
