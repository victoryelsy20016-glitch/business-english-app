"""Mezcla de la pista 4.4. Voces sin procesar: solo recorte de silencios y volumen.
Ambientes reutilizados de la 4.1 (h_bed, h_chime2, r_paper)."""
import subprocess,sys,numpy as np
D=sys.argv[1] if len(sys.argv)>1 else 'D0'   # D0 = 4.4, D0b = 4.4b
SR=44100
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'raw/{f}.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(float)
db=lambda x:10**(x/20)
def act(x):
    h=441;e=np.array([np.mean(x[i:i+h]**2) for i in range(0,len(x)-h,h)]); d=10*np.log10(e+1e-12); return 10*np.log10(e[d>np.percentile(d,95)-20].mean())
def trim(x,pad=.04):
    p=act(x); h=221;e=np.array([10*np.log10(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)])
    i=np.where(e>p-38)[0]; a=max(0,i[0]*h-int(pad*SR)); b=min(len(x),(i[-1]+1)*h+int(pad*SR)); y=x[a:b].copy(); n=int(.008*SR)
    y[:n]*=np.linspace(0,1,n)[:,None]; y[-n:]*=np.linspace(1,0,n)[:,None]
    q=e[i[0]:i[-1]]<p-35; run=best=0
    for v in q: run=run+1 if v else 0; best=max(best,run)
    return y,best*h/SR
# (toma, pausa antes)
S=[(D,.25),('M1',2.6),('H1',.6),('M2',.5),('L1',.55),('R1',.08),('L2',.6),('M3',.55),('L3',.7),('M4',.55),('R2',.6),('L4',.45),('M5',.55),('H2',.6),('L5',.4),('M6',.7),('L6',.7),('M7',.15),('L7',.45),('M8',.8)]
V=[];t=0;T={}
for k,g in S:
    x=load(k); y,sil=trim(x); gain=-18-act(y); y=y*db(gain); t+=g; T[k]=(t,t+len(y)/SR); V.append((t,y))
    print(f'{k:3s} {t:6.2f}-{t+len(y)/SR:6.2f} gan {gain:5.1f} dB  silencio interno max {sil:.2f}s'); t+=len(y)/SR
N=int((t+2.2)*SR); voz=np.zeros((N,2)); amb=np.zeros((N,2))
def put(b,x,at):
    a=int(at*SR); e=min(N,a+len(x)); b[a:e]+=x[:e-a]
for a,y in V: put(voz,y,a)
# sala: bucle con fundido, entra despues de la locucion
bed=load('h_bed')[int(.3*SR):-int(.4*SR)]; n=int(2*SR); ini=T[D][1]+1.6; need=int((N/SR-ini)*SR); th=np.linspace(0,np.pi/2,n)[:,None]
loop=bed.copy()
while len(loop)<need: loop=np.concatenate([loop[:-n],loop[-n:]*np.cos(th)+bed[:n]*np.sin(th),bed[n:]])
loop=loop[:need]*db(-46-10*np.log10(np.mean(bed**2)))
f=int(.6*SR); loop[:f]*=np.linspace(0,1,f)[:,None]; f=int(1.6*SR); loop[-f:]*=np.linspace(1,0,f)[:,None]; put(amb,loop,ini)
def spot(k,a,b,lv,at):
    x=load(k)[int(a*SR):int(b*SR)].copy(); m=int(.05*SR); x[:m]*=np.linspace(0,1,m)[:,None]; x[-m:]*=np.linspace(1,0,m)[:,None]
    put(amb,x*db(lv)/np.abs(x).max(),at)
spot('h_chime2',0,1.4,-27,ini+.05)           # tono de videollamada, antes de hablar
spot('r_paper',3.9,4.95,-34,T['M3'][1]-.1)   # papel, pausa de Leo
w=voz+amb
pk=20*np.log10(np.abs(w).max()); print('pico',round(pk,1),'duracion',round(N/SR,1),'voz-sala',-18+46,'dB')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_f32le','out/pre.wav'],input=w.astype(np.float32).tobytes(),check=True)
