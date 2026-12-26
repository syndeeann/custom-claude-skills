import subprocess as sp, numpy as np, json
SR=48000; SEP='/home/claude/kb2/sep/htdemucs'; T=json.load(open('timeline.json'))
L=sum(T['end'])+0.2; N=int(L*SR); bus={k:np.zeros((N,2),np.float32) for k in ['dia','vo','sfx','amb','mus']}
def load(path,af=None,a=0,b=None):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(b-a)] if b else [])+['-i',path]
    if af: c+=['-af',af]
    c+=['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(sp.check_output(c),np.float32).reshape(-1,2).copy()
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
def norm(x,db):
    act=x[np.abs(x).max(1)>0.01]; r=rms_db(act) if len(act) else -90
    return x*10**((db-r)/20)
def put(bn,x,t,g_db=0,fi=0.02,fo=0.05):
    x=x.copy(); n=len(x); a=int(fi*SR); b=int(fo*SR)
    if a: x[:a]*=np.linspace(0,1,a)[:,None]
    if b: x[-b:]*=np.linspace(1,0,b)[:,None]
    s=int(t*SR); e=min(N,s+n); bus[bn][s:e]+=x[:e-s]*10**(g_db/20)
DIA="highpass=f=90,afftdn=nf=-30,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.2:g=3.5,aexciter=amount=2:drive=6:freq=2500,acompressor=threshold=-26dB:ratio=4:attack=3:release=80:makeup=3,aecho=0.8:0.4:22|38:0.12|0.07"
VO=DIA+",aecho=0.8:0.6:40|70:0.18|0.10"
def st(k): return T[k][0]
def dia(clip,a,b,t,db=-19,af=None):
    put('dia',norm(load(f'{SEP}/{clip}/vocals.wav',af or DIA,a,b),db+3.5),t)
def vo(f,a,b,t,db=-20,af=None):
    put('vo',norm(load(f'{SEP}/{f}/vocals.wav',af or VO,a,b),db+2.5),t,fi=0.03,fo=0.15)
def foley(clip,a,b,t,db): put('sfx',norm(load(f'{SEP}/{clip}/no_vocals.wav',None,a,b),db),t,fi=0.05,fo=0.15)
def sfx(n,t,db=-14,a=0,b=None,fo=0.05): put('sfx',norm(load(f'sfx/{n}.wav',None,a,b),db),t,fo=fo)
def bed(n,t0,t1,db,bn='amb',fade=0.8):
    x=load(f'sfx/{n}.wav',None,0,t1-t0); put(bn,norm(x,db),t0,fi=fade,fo=fade)
# --- ambience ---
bed('amb_room',0,st('s04'),-40)
bed('amb_kitchen',st('s04'),st('s06'),-40)
bed('amb_room',st('s06'),st('s06freeze')+0.6,-40)
bed('drone_tension',st('keyflash'),st('s08'),-38)
bed('amb_kitchen',st('s08'),st('flash'),-42)
bed('amb_room',st('s09'),st('s10'),-41)
bed('rain',st('s10'),L-0.3,-36,fade=1.5)
# --- dialogue (Flow audio, music removed) ---
dia('ep2-01-take1',2.6,6.0,st('s01')+1.8,-19)
dia('ep2-02-take1',1.8,6.0,st('s02')+1.6,-21)
dia('ep2-08-take1',1.5,5.5,st('s08')+1.5,-24,af=DIA+',lowpass=f=6000')     # Miguel mutters while he poisons
dia('ep2-10-take1',2.0,6.0,st('s10')+1.2,-22)
dia('ep2-11-take1',1.0,5.0,st('s11')+1.0,-21)
dia('ep2-12-take2',1.0,6.4,st('s12')+0.4,-20)
dia('ep2-13-take1',0.0,7.0,st('s13'),-21)
# --- voice passes: Pining off-screen, Celia's inner voice ---
vo('vp2a-take2',0.0,2.8,st('s03')+1.6,-21,af=DIA)   # Pining is in shot behind Celia
vo('vp2a-take2',3.2,4.6,st('s05')+2.2,-20,af=DIA)
vo('vp2b',0.0,2.1,st('s07a')+0.25)
vo('vp2b',3.3,5.1,st('s07b')+0.6)
vo('vp2b',5.2,6.0,st('s08hold')+0.2,-21)
# --- foley from the clips where Flow's background has no music ---
foley('ep2-01-take1',0.8,6.0,st('s01'),-32)
foley('ep2-03-take1',0.2,4.0,st('s03'),-30)
foley('ep2-04-take1',0.3,3.3,st('s04'),-28)
foley('ep2-05-take1',0.4,5.0,st('s05'),-22)
foley('ep2-06-take1',0.0,4.6,st('s06'),-28)
# --- designed effects ---
put('sfx',norm(load(f'{SEP}/ep2-02-take1/vocals.wav','highpass=f=200',0.9,1.8),-22),st('s02')+0.7,fi=0.01,fo=0.1)   # the real tear (separated into the vocal stem)
sfx('whoosh',st('s03')+0.9,-26)
sfx('jingle',st('s04')+2.6,-24)
for k in range(7): sfx('drip',st('s07a')+0.3+k*0.72,-27)
sfx('whoosh',st('keyflash')-0.15,-20); sfx('jingle',st('keyflash')+0.05,-24); sfx('whoosh',st('potflash')-0.15,-20)
sfx('whoosh',st('s06freeze')+0.2,-20); sfx('rewind',st('rewind')-0.05,-15); sfx('whoosh',st('title')-0.2,-22)
sfx('heartbeat',st('s07a'),-30,b=12.0,fo=1.0)
sfx('whoosh',st('flash')-0.3,-18)
sfx('creak',st('s11')+0.3,-26)
sfx('thunder',st('s11')+0.2,-30)
sfx('thunder',st('s13')+6.3,-26)
sfx('heartbeat',st('s14'),-24,b=du if False else T['s14'][1],fo=0.3)
# --- score with ramps and silence before the hits ---
x=load('a/score.wav'); n=min(len(x),N); x=x[:n]; g=np.ones(n,np.float32)
def ramp(a,b,db,f=0.6):
    i,j=int(a*SR),int(b*SR); k=int(f*SR); v=10**(db/20); seg=np.full(j-i,v,np.float32)
    seg[:k]=np.linspace(1,v,k); seg[-k:]=np.linspace(v,1,k); g[i:j]*=seg
def dip(t_hit,pre=0.5,db=-24,fall=0.08):
    i0,i1=int((t_hit-pre)*SR),int(t_hit*SR); k=int(fall*SR); v=10**(db/20)
    seg=np.full(i1-i0,v,np.float32); seg[:k]=np.linspace(1,v,k); g[i0:i1]*=seg
ramp(st('keyflash'),st('flash'),4); ramp(st('s12'),st('s13'),5)
dip(st('title')+0.05,0.35); dip(st('flash'),0.4); dip(st('s12')+4.7,0.5); dip(st('end')+0.6,0.6,-30)
put('mus',x*g[:,None],0,0,fi=0,fo=0.5)
# end card: cut the rain and the heartbeat to near silence before the last hit
e=int((st('end')+0.05)*SR); e2=int((st('end')+0.6)*SR)
for k in ['amb','sfx']: bus[k][e:e2]*=np.linspace(1,0.05,e2-e)[:,None]; bus[k][e2:]*=0.05
voice=np.abs(bus['dia']).max(1)+np.abs(bus['vo']).max(1)
from scipy.ndimage import maximum_filter1d, uniform_filter1d
env=maximum_filter1d((voice>0.01).astype(np.float32),size=int(0.7*SR),origin=-int(0.25*SR))
env=uniform_filter1d(env,size=int(0.12*SR)); duck=(1-0.7*np.clip(env,0,1))[:,None]
mix=bus['dia']*1.12+bus['vo']*1.12+bus['sfx']+bus['amb']*duck+bus['mus']*duck*0.78
mix.astype(np.float32).tofile('a/ep2_mix.f32')
for k2 in bus: print(k2, round(rms_db(bus[k2][np.abs(bus[k2]).max(1)>1e-4]),1) if np.abs(bus[k2]).max()>0 else '-')
