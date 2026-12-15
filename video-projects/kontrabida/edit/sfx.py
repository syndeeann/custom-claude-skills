import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf
SR=48000; rng=np.random.default_rng(7)
def save(n,x,g=0.9):
    x=x/ (np.max(np.abs(x))+1e-9)*g
    wf.write(f'sfx/{n}.wav',SR,np.stack([x,x],1).astype(np.float32))
def t(d): return np.arange(int(SR*d))/SR
def env(d,a=0.01,r=None):
    n=int(SR*d); e=np.ones(n); na=int(SR*a); e[:na]=np.linspace(0,1,na)
    if r: nr=int(SR*r); e[-nr:]*=np.linspace(1,0,nr)
    return e
def bp(x,lo,hi,o=4): b,a=ss.butter(o,[lo,hi],'band',fs=SR); return ss.lfilter(b,a,x)
def lp(x,f,o=4): b,a=ss.butter(o,f,'low',fs=SR); return ss.lfilter(b,a,x)
# string drone A minor (A1,E2,A2,C3) detuned saws, slow swell, 20 s loopable-ish
d=20; T=t(d); x=0
for f in [55,82.41,110,130.81,164.81]:
    for dt in (-0.6,0,0.7): x=x+ss.sawtooth(2*np.pi*(f+dt)*T)*(0.5 if f>120 else 1)
x=lp(x,700); x*= (0.6+0.4*np.sin(2*np.pi*T/9))*env(d,3,3); save('drone_tension',x,0.5)
# sad pad (C major-ish lower brighter) for victim beats
x=0
for f in [130.81,164.81,196,261.63]:
    for dt in (-0.4,0.4): x=x+ss.sawtooth(2*np.pi*(f+dt)*T)
x=lp(x,1100)*env(d,2.5,3); save('pad_sad',x,0.4)
# piano-ish notes
def note(f,d=3.0):
    T=t(d); x=sum(np.sin(2*np.pi*f*k*T)/k**1.3*np.exp(-T*(1.6+k*0.7)) for k in range(1,7)); return x*env(d,0.005)
save('piano_low',note(110,4),0.6); save('piano_A',note(220,3.5),0.5); save('piano_E',note(329.63,3.5),0.45)
# deep drum hit
T=t(2.5); f=60*np.exp(-T*3)+38; x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-T*2.2)+lp(rng.standard_normal(len(T)),300)*np.exp(-T*18)*0.6
save('drum_hit',x,0.95)
# sting: drum + low piano cluster
st=np.zeros(int(SR*4)); st[:len(x)]+=x; nl=note(55,4); st[:len(nl)]+=nl*0.8; save('sting',st,0.95)
# whoosh
T=t(0.9); n=bp(rng.standard_normal(len(T)),300,4000,2); e=np.sin(np.pi*T/0.9)**2; save('whoosh',n*e,0.7)
# splash: noise burst low-mid with fast decay + droplets
T=t(1.0); n=bp(rng.standard_normal(len(T)),200,6000,2)*np.exp(-T*7)*env(1.0,0.02)
for k in range(25):
    s=int(rng.uniform(0.1,0.8)*SR); L=int(0.02*SR); n[s:s+L]+=np.sin(2*np.pi*rng.uniform(1500,4000)*t(0.02))*np.exp(-t(0.02)*200)*0.3
save('splash',n,0.8)
# slap: sharp transient + body
T=t(0.4); n=bp(rng.standard_normal(len(T)),800,7000,2)*np.exp(-T*60)+np.sin(2*np.pi*180*T)*np.exp(-T*40)*0.5
save('slap',n,0.95)
# tape rewind screech 1.2s
T=t(1.2); f=np.linspace(2200,300,len(T)); x=ss.sawtooth(2*np.pi*np.cumsum(f)/SR,0.3)*0.4+bp(rng.standard_normal(len(T)),1000,8000,2)*0.5
x=x*(0.5+0.5*ss.square(2*np.pi*14*T)*0.5+0.25); save('rewind',lp(x,9000)*env(1.2,0.02,0.2),0.7)
# clock tick track 20s (tick-tock every 0.5s)
d=20; x=np.zeros(int(SR*d)); tk=bp(rng.standard_normal(int(0.03*SR)),2000,6000,2)*np.exp(-t(0.03)*300)
for i,s in enumerate(np.arange(0,d-0.1,0.5)): p=int(s*SR); x[p:p+len(tk)]+=tk*(1 if i%2==0 else 0.7)
save('clock',x,0.5)
# fast clock (ticks every 0.25s)
x=np.zeros(int(SR*d))
for i,s in enumerate(np.arange(0,d-0.1,0.25)): p=int(s*SR); x[p:p+len(tk)]+=tk*(1 if i%2==0 else 0.7)
save('clock_fast',x,0.5)
# heartbeat
x=np.zeros(int(SR*d)); hb=np.sin(2*np.pi*50*t(0.12))*np.exp(-t(0.12)*30)
for s in np.arange(0,d-0.5,0.85): p=int(s*SR); x[p:p+len(hb)]+=hb; q=p+int(0.22*SR); x[q:q+len(hb)]+=hb*0.7
save('heartbeat',x,0.7)
# night garden ambience: soft wind + crickets
d=20; T=t(d); w=lp(rng.standard_normal(len(T)),400)*(0.6+0.4*np.sin(2*np.pi*T/7))
cr=np.zeros(len(T))
for s in np.arange(0,d-0.2,0.6):
    p=int((s+rng.uniform(0,0.3))*SR); L=int(0.12*SR); cr[p:p+L]+=np.sin(2*np.pi*4300*t(0.12))*(ss.square(2*np.pi*60*t(0.12))>0)*0.15
save('amb_garden',w*0.5+cr,0.35)
# hallway room tone
save('amb_room',lp(rng.standard_normal(len(T)),250),0.2)
# kitchen: fridge hum
save('amb_kitchen',np.sin(2*np.pi*60*T)*0.3+np.sin(2*np.pi*120*T)*0.15+lp(rng.standard_normal(len(T)),500)*0.4,0.25)
# whisper bed / underwater muffled party: lowpassed noise with slow mod
save('muffled',lp(rng.standard_normal(len(T)),350)*(0.7+0.3*np.sin(2*np.pi*T*1.3)),0.35)
print('ok')
