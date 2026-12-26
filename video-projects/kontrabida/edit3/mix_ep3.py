import subprocess as sp, numpy as np, json
SR=48000; SEP='/home/claude/kb3/sep/htdemucs'; T=json.load(open('timeline.json'))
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
OUT=DIA.replace("aecho=0.8:0.4:22|38:0.12|0.07","aecho=0.8:0.5:60|110:0.25|0.15")          # shouted out into the night
INNER=DIA+",aecho=0.8:0.6:40|70:0.18|0.10"
def st(k): return T[k][0]
def du(k): return T[k][1]
def dia(clip,a,b,t,db=-19,af=None,fo=0.05):
    put('dia',norm(load(f'{SEP}/{clip}/vocals.wav',af or DIA,a,b),db+3.5),t,fo=fo)
def vo(f,a,b,t,db=-20,af=None):
    put('vo',norm(load(f'{SEP}/{f}/vocals.wav',af or INNER,a,b),db+2.5),t,fi=0.03,fo=0.15)
def foley(clip,a,b,t,db): put('sfx',norm(load(f'{SEP}/{clip}/no_vocals.wav',None,a,b),db),t,fi=0.05,fo=0.15)
def sfx(n,t,db=-14,a=0,b=None,fo=0.05): put('sfx',norm(load(f'sfx/{n}.wav',None,a,b),db),t,fo=fo)
def bed(n,t0,t1,db,af=None,fade=0.8):
    x=load(f'sfx/{n}.wav',af,0,t1-t0)
    while len(x)<int((t1-t0)*SR): x=np.concatenate([x,load(f'sfx/{n}.wav',af)])
    put('amb',norm(x[:int((t1-t0)*SR)],db),t0,fi=fade,fo=fade)
# --- ambience: one rain, heard from wherever we are ---
bed('rain',0,st('s06'),-30,fade=0.3)
bed('rain',st('s06'),st('s04freeze'),-40,af='lowpass=f=900')              # behind the door
bed('rain',st('s04freeze'),st('title'),-30,fade=0.2)
bed('rain',st('s08a'),st('toast'),-35,fade=0.4)
bed('amb_garden',st('toast'),st('clipping'),-44,fade=0.3)
bed('amb_room',st('clipping'),st('flash'),-44,fade=0.2)
bed('rain',st('s11'),st('s12')+3.4,-31,fade=0.4)
bed('rain',st('s12')+3.0,st('s14'),-46,fade=0.6)                           # the hush after "Kapatid ni Ana."
bed('rain',st('s14'),st('s16')+2.1,-40,af='lowpass=f=1200',fade=1.0)       # on the hotel glass
# --- the suitcase: the clip's own impact, the score hit on top ---
foley('ep3-01-take1',0.0,3.3,st('s01'),-27)
# --- dialogue (Flow voices, music removed) ---
vo('vp3a-take1',1.3,2.8,st('s01')+1.15,-15,af=OUT)                         # "Lumayas ka!" lands with the suitcase
dia('ep3-02-take1',0.45,3.75,st('s02'),-16)
dia('ep3-03-take1',1.75,4.95,st('s03'),-19)
dia('ep3-04-take1',1.7,5.62,st('s04'),-24,af=DIA+',lowpass=f=7000')       # whisper
dia('ep3-06-take1',1.8,6.04,st('s06')+1.8,-21,fo=0.02)
dia('ep3-08-take2',1.5,2.35,st('s08a')+1.5,-24)                            # the chuckle
dia('ep3-08-take2',3.35,5.75,st('s08b'),-21)
vo('vp3b-take1',0.85,4.5,st('s09')+0.25,-20)                               # inner voice, line 1
vo('vp3b-take1',5.2,7.6,st('s09')+3.9,-20)                                 # line 2, over the clipping
dia('ep3-11-take1',1.0,5.2,st('s11'),-20)
dia('ep3-12-take1',0.2,4.2,st('s12'),-21)
dia('ep3-14-take1',0.6,5.6,st('s14'),-21)
dia('ep3-15-take1',0.8,5.9,st('s15'),-21)
# --- designed: the REWIND transition only ---
sfx('rewind',st('s04freeze')+0.05,-16)
# --- score with dips and silence before the hits ---
x=load('a/score.wav'); n=min(len(x),N); x=x[:n]; g=np.ones(n,np.float32)
def ramp(a,b,db,f=0.6):
    i,j=int(a*SR),int(b*SR); k=int(f*SR); v=10**(db/20); seg=np.full(j-i,v,np.float32)
    seg[:k]=np.linspace(1,v,k); seg[-k:]=np.linspace(v,1,k); g[i:j]*=seg
def dip(t_hit,pre=0.5,db=-24,fall=0.08):
    i0,i1=int((t_hit-pre)*SR),int(t_hit*SR); k=int(fall*SR); v=10**(db/20)
    seg=np.full(i1-i0,v,np.float32); seg[:k]=np.linspace(1,v,k); g[i0:i1]*=seg
ramp(st('s01')+1.6,st('s04'),3); ramp(st('s15'),st('s16'),4)
dip(st('title')+0.05,0.35); dip(st('flash'),0.4); dip(st('s16')+2.25,1.6,-40,fall=0.5)
put('mus',x*g[:,None],0,0,fi=0,fo=0.5)
# Ana turns: let the rain fade out under her before the drum
e=int((st('s16')+0.4)*SR); e2=int((st('s16')+2.1)*SR)
bus['amb'][e:e2]*=np.linspace(1,0.03,e2-e)[:,None]; bus['amb'][e2:]*=0.03
voice=np.abs(bus['dia']).max(1)+np.abs(bus['vo']).max(1)
from scipy.ndimage import maximum_filter1d, uniform_filter1d
env=maximum_filter1d((voice>0.01).astype(np.float32),size=int(0.7*SR),origin=-int(0.25*SR))
env=uniform_filter1d(env,size=int(0.12*SR)); duck=(1-0.7*np.clip(env,0,1))[:,None]
mix=bus['dia']*1.12+bus['vo']*1.12+bus['sfx']+bus['amb']*duck+bus['mus']*duck*0.78
mix.astype(np.float32).tofile('a/ep3_mix.f32')
for k2 in bus: print(k2, round(rms_db(bus[k2][np.abs(bus[k2]).max(1)>1e-4]),1) if np.abs(bus[k2]).max()>0 else '-')
