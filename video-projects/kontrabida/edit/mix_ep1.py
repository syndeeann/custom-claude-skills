import subprocess as sp, numpy as np, json, io
SR=48000; SEP='/home/claude/sep/htdemucs'; T=json.load(open('timeline.json'))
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
    x=load(f'{SEP}/{clip}/vocals.wav',af or DIA,a,b); put('dia',norm(x,db+3.5),t)
def vo(f,a,b,t,db=-20):
    x=load(f'{SEP}/{f}/vocals.wav',VO,a,b); put('vo',norm(x,db+2.5),t,fi=0.03,fo=0.15)
def sfx(n,t,db=-14,a=0,b=None,fo=0.05): put('sfx',norm(load(f'sfx/{n}.wav',None,a,b),db),t,fo=fo)
def bed(n,t0,t1,db,bn='amb',fade=0.8):
    x=load(f'sfx/{n}.wav',None,0,t1-t0); x=norm(x,db); put(bn,x,t0,fi=fade,fo=fade)
# --- ambience ---
bed('amb_garden',0,st('s07freeze'),-36)
bed('muffled',st('s08'),st('s14'),-34)
bed('amb_garden',st('s08'),st('s14'),-42)
bed('amb_kitchen',st('s14'),st('s15'),-38)
bed('amb_room',st('s15photo'),st('s17'),-40)
bed('amb_garden',st('s17'),L-0.2,-40)
# --- dialogue (isolated from Flow audio; its music removed) ---
dia('ep1-01-take1',3.4,5.0,st('s01b'),-26)          # gasp/whimper under the aftermath
dia('ep1-03-take1',0.8,4.0,st('s03')+0.8,-18)        # "Hindi ka bagay sa pamilyang 'to."
dia('ep1-04-take1',0.95,3.3,st('s04')-1.65,-17,af=DIA+',aecho=0.8:0.55:180|320:0.25|0.15')  # off-screen over Celia, echo into the slow-mo embrace
dia('ep1-05-take1',0.0,4.0,st('s05'),-20)            # "Ano pong ginawa ko?"
dia('ep1-06-take1',0.8,5.0,st('s06')+0.8,-21)        # titas
dia('ep1-13-take2',0.6,6.0,st('s13')+0.6,-21)        # whisper
dia('ep1-14-take1',0.4,7.0,st('s14')+0.4,-18)        # Pining + Celia
dia('ep1-15-take1',0.5,7.0,st('s15')-1.75,-20)        # "Una si Ana..."
dia('ep1-16-take1',0.6,5.0,st('s16')+0.6,-19)        # the vow
x=load(f'{SEP}/ep1-12-take2/no_vocals.wav',None,0.5,5); put('sfx',norm(x,-19),st('s12')); sfx('whoosh',st('s12')+0.8,-18); sfx('splash',st('s12')+2.0,-20)  # real shatter + gasp
# --- inner voice (voice passes, Celia B voice) ---
vo('vp1b',0.7,4.7,st('s08')+0.9)                     # "Ang ganda ng kasal. Gaya ng dalawang nauna."
vo('vp1b',5.55,8.0,st('s10')+2.0)                    # "Kung sisigaw ako, anak ko ang makukulong."
vo('vp1a',0.0,3.15,st('s10')+4.9)                    # "Kung tatahimik ako, siya ang mamamatay."
vo('vp1a',3.9,6.65,st('s11')+2.2)                    # "Kung teleserye 'to, ako ang kontrabida."
vo('vp1a',7.05,7.7,st('s11')+4.85,-18)               # "Sige."
# --- sfx ---
sfx('whoosh',st('flash')-0.35,-20); sfx('splash',st('flash')-0.05,-14)
sfx('slap',st('s01b')+1.25,-10); sfx('rewind',st('rewind')-0.1,-16); sfx('whoosh',st('title')-0.2,-22)
sfx('clock',st('s10'),-30,b=T['s10'][1]); sfx('clock_fast',st('s11'),-28,b=T['s11'][1])
sfx('heartbeat',st('s13'),-28,b=T['s13'][1],fo=1.0)
sfx('clock',st('s15photo'),-32,b=T['s15photo'][1]+T['s15'][1])

# --- orchestral score (VSCO 2 CE, CC0) ---
x=load('a/score.wav')[:N].copy()
g=np.ones(len(x),np.float32)
def ramp(a,b,db,f=0.6):
    i,j=int(a*SR),int(b*SR); k=int(f*SR); v=10**(db/20); seg=np.full(j-i,v,np.float32)
    seg[:k]=np.linspace(1,v,k); seg[-k:]=np.linspace(v,1,k); g[i:j]*=seg
ramp(st('s08'),st('s12'),5); ramp(st('s13'),st('s14'),7)
put('mus',x*g[:,None],0,0,fi=0,fo=0.5)
# duck music/amb under dialogue + vo
voice=np.abs(bus['dia']).max(1)+np.abs(bus['vo']).max(1)
from scipy.ndimage import maximum_filter1d, uniform_filter1d
mask=(voice>0.01).astype(np.float32)
env=maximum_filter1d(mask,size=int(0.7*SR),origin=-int(0.25*SR))
env=uniform_filter1d(env,size=int(0.12*SR))
duck=(1-0.7*np.clip(env,0,1))[:,None]
mix=bus['dia']*1.12+bus['vo']*1.12+bus['sfx']+bus['amb']*duck+bus['mus']*duck*0.78
mix.astype(np.float32).tofile('a/ep1_mix.f32')
for k2 in bus: print(k2, round(rms_db(bus[k2][np.abs(bus[k2]).max(1)>1e-4]),1) if np.abs(bus[k2]).max()>0 else '-')
