"""Mezcla de la pista 4.1 (Meetings at Verdeo). Voces sin procesar: solo recorte de silencios y volumen.
Locución de Daniel en silencio total, 1,6 s de silencio, y cuatro escenas con ambiente muy sutil."""
import subprocess, numpy as np, json, sys
SR=44100; R='raw/'; OUT='out/'   # raw/: las tomas bajadas de ElevenLabs con estos nombres
def load(f, ch=2):
    raw=subprocess.run(['ffmpeg','-v','error','-i',R+f+'.mp3','-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).reshape(-1,ch).astype(np.float64)
def db(x): return 10**(x/20)
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def maxwin_db(x, win=0.1):
    w=int(win*SR); m=np.mean(x**2,axis=1) if x.ndim>1 else x**2
    c=np.cumsum(np.concatenate([[0],m])); r=(c[w:]-c[:-w])/w; return 10*np.log10(r.max()+1e-20)
def trim(x, thr=-48, pad=0.03):
    e=np.abs(x).max(axis=1); idx=np.where(e>db(thr))[0]; a=max(0,idx[0]-int(pad*SR)); b=min(len(x),idx[-1]+int(pad*SR)); y=x[a:b].copy()
    n=int(0.005*SR); y[:n]*=np.linspace(0,1,n)[:,None]; y[-n:]*=np.linspace(1,0,n)[:,None]; return y
def extend(x, need, xf=1.0):
    """Alarga un ambiente con un bucle fundido, respetando el ritmo si lo tiene (p. ej. el tictac)."""
    x=x[int(0.15*SR):len(x)-int(0.25*SR)]; n=int(xf*SR)
    env=np.abs(x).mean(axis=1); h=441; e=env[:len(env)//h*h].reshape(-1,h).mean(axis=1); e=e-e.mean()
    ac=np.correlate(e,e,'full')[len(e)-1:]; ac/=ac[0]+1e-12; lo,hi=int(0.4*SR/h),int(2.5*SR/h); k=lo+int(np.argmax(ac[lo:hi])); T=k*h if ac[k]>0.25 else 0
    while len(x)<need:
        L=len(x); back=int(4.0*SR)
        if T: back=int(round(back/T))*T
        s=L-n-back; tail=x[L-n:]; head=x[s:s+n]; t=np.linspace(0,np.pi/2,n)[:,None]
        x=np.concatenate([x[:L-n], tail*np.cos(t)+head*np.sin(t), x[s+n:]])
    return x[:need], T/SR
# ── voces ──
I={'daniel':-22.8,'ana':-24.9,'leo':-20.9,'rafael':-23.5,'helena':-25.7}   # LUFS medidos de cada toma
V={k:trim(load(k,2))*db(-16.0-I[k]) for k in I}
D={k:len(v)/SR for k,v in V.items()}
# ── línea de tiempo ──
PAD=0.25; SIL=1.6; LEAD_A=1.3; TAIL=0.6; XF=1.2; LEAD=0.9; END_TAIL=1.0; END_FADE=1.5
t={}; t['daniel']=PAD; sA=PAD+D['daniel']+SIL; t['ana']=sA+LEAD_A
xB=t['ana']+D['ana']+TAIL; t['leo']=xB+XF+LEAD
xC=t['leo']+D['leo']+TAIL; t['rafael']=xC+XF+LEAD
xD=t['rafael']+D['rafael']+TAIL; t['helena']=xD+XF+LEAD
endv=t['helena']+D['helena']; TOTAL=endv+END_TAIL+END_FADE+0.3
N=int(TOTAL*SR); voice=np.zeros((N,2)); amb=np.zeros((N,2))
def put(buf,x,at,g=1.0):
    a=int(at*SR); b=min(N,a+len(x)); buf[a:b]+=x[:b-a]*g
for k in V: put(voice,V[k],t[k])
def scene(bed, target, start, end, fin=XF, fout=XF, extra=None):
    """Ambiente de una escena entre start y end (incluye los fundidos de entrada y salida)."""
    need=int((end-start)*SR); x,T=extend(load(bed),need); x=x*db(target-BED[bed])
    if extra is not None: x=x+extra[:need]
    n1=int(fin*SR); n2=int(fout*SR); x[:n1]*=np.sin(np.linspace(0,np.pi/2,n1))[:,None]; x[-n2:]*=np.cos(np.linspace(0,np.pi/2,n2))[:,None]
    put(amb,x,start); return T
BED={'a_bed':-35.7,'a_conveyor':-35.6,'l_bed':-48.9,'r_bed':-44.1,'h_bed':-44.8}
LV=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
bedA=LV.get('bedA',-37); bedO=LV.get('bed',-38)
eA=xB+XF; needA=int((eA-sA)*SR); conv,_=extend(load('a_conveyor'),needA,xf=0.6); conv=conv*db(LV.get('conv',-44)-BED['a_conveyor'])
scene('a_bed',bedA,sA,eA,fin=0.6,extra=conv)
scene('l_bed',bedO,xB,xC+XF); Tr=scene('r_bed',bedO,xC,xD+XF); scene('h_bed',bedO,xD,endv+END_TAIL+END_FADE,fout=END_FADE)
# ── detalles ──
def spot(f, a, b, target, at, win=0.1, fade=0.08):
    x=load(f)[int(a*SR):int(b*SR)].copy(); n=int(fade*SR); x[:n]*=np.linspace(0,1,n)[:,None]; x[-n:]*=np.linspace(1,0,n)[:,None]
    put(amb,x,at,db(target-maxwin_db(x,win))); return at,at+(b-a)
S=[]
S.append(('teclado 1',)+spot('l_keys',0.2,5.9,LV.get('keys',-37),xB+0.5))
S.append(('teléfono lejano',)+spot('l_phone',0.3,3.4,LV.get('phone',-39),t['leo']+6.6,win=0.5,fade=0.3))
S.append(('teclado 2',)+spot('l_keys',0.2,4.5,LV.get('keys2',LV.get('keys',-37)-1),t['leo']+9.2))
S.append(('papel (antes de hablar)',)+spot('r_paper',3.9,4.95,LV.get('paper',-33),t['rafael']-1.35))
S.append(('papel (pausa)',)+spot('r_paper',0.5,1.6,LV.get('paper',-33)-5,t['rafael']+9.45))
S.append(('tono de videollamada',)+spot('h_chime2',0.0,1.42,LV.get('chime',-27),xD+0.55,win=0.05,fade=0.01))
mix=voice+amb
info=dict(total=TOTAL,times=t,dur=D,scenes=dict(A=sA,B=xB,C=xC,D=xD),spots=S,tick=Tr,
          amb_peak=20*np.log10(np.abs(amb).max()+1e-12), voice_peak=20*np.log10(np.abs(voice).max()))
def write(x,name):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',OUT+name],input=x.astype(np.float32).tobytes(),check=True)
write(mix,'premaster.wav'); write(amb,'amb_only.wav'); write(voice,'voice_only.wav')
print(json.dumps(info,indent=1,default=lambda o: round(float(o),2) if isinstance(o,(float,np.floating)) else o))
