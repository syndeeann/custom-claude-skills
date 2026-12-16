import numpy as np, soundfile as sf, re, glob, os, scipy.signal as ss
SR=48000; V='/home/claude/vsco'
NOTE={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def midi(n): m=re.match(r'([A-G]#?)(-?\d)',n); return 12*(int(m.group(2))+1)+NOTE[m.group(1)]
_cache={}
def load(f):
    if f in _cache: return _cache[f]
    x,sr=sf.read(f,dtype='float32',always_2d=True)
    if x.shape[1]==1: x=np.repeat(x,2,1)
    x=x[:,:2]
    if sr!=SR: x=ss.resample_poly(x,SR,sr,axis=0).astype(np.float32)
    _cache[f]=x; return x
def index(pattern,rx,vel):
    d={}
    for f in glob.glob(f'{V}/{pattern}'):
        m=re.search(rx,os.path.basename(f))
        if m and (vel is None or m.group(2)==vel): d.setdefault(midi(m.group(1)),f)
    return d
INST={
 'vln':index('Strings/Violin Section/susVib/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'vlntrem':index('Strings/Violin Section/Trem/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'vla':index('Strings/Viola Section/susvib/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'vc':index('Strings/Cello Section/susvib/*.wav',r'_([A-G]#?\d)_v(\d)','3'),
 'vctrem':index('Strings/Cello Section/trem/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'cb':index('Strings/Solo Contrabass/SusVib/*.wav',r'_([A-G]#?\d)_v(\d)','3'),
 'cbtrem':index('Strings/Solo Contrabass/Trem/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'hn':index('Brass/F Horn/sus/*.wav',r'_([A-G]#?\d)_v(\d)','3'),
 'tuba':index('Brass/Tuba/sus/*.wav',r'_([A-G]#?\d)_v(\d)','3'),
 'vcspic':index('Strings/Cello Section/spic/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'vlnspic':index('Strings/Violin Section/Spic/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'cbspic':index('Strings/Solo Contrabass/Spic/*.wav',r'_([A-G]#?\d)_v(\d)','3'),
 'vlnpizz':index('Strings/Violin Section/Pizz/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
 'tbn':index('Brass/Tenor Trombone/sus/*.wav',r'_([A-G]#?\d)_v(\d)','2'),
}
pn={}
for f in glob.glob(f'{V}/Keys/Upright Piano/Player_dyn2_rr1_*.wav'):
    i=int(re.search(r'_(\d+)\.wav',f).group(1)); pn[21+2*i]=f
INST['pno']=pn
def pick(inst,n):
    d=INST[inst]; m=midi(n); k=min(d,key=lambda k:abs(k-m)); return d[k],m-k
def shift(x,semi):
    if semi==0: return x
    r=2**(semi/12); n=int(len(x)/r); idx=np.arange(n)*r
    return np.stack([np.interp(idx,np.arange(len(x)),x[:,c]) for c in range(2)],1).astype(np.float32)
class Score:
    def __init__(s,L): s.N=int(L*SR); s.bus=np.zeros((s.N,2),np.float32)
    def add(s,x,t,g_db):
        p=int(t*SR); e=min(s.N,p+len(x));
        if e>p: s.bus[p:e]+=x[:e-p]*10**(g_db/20)
    def note(s,inst,n,t,dur,g_db=-12,att=0.3,rel=1.0,cresc=None):
        f,semi=pick(inst,n); x=shift(load(f),semi); L=int((dur+rel)*SR)
        x=x[int(0.05*SR):]  # skip silence at start
        if len(x)<L: x=np.concatenate([x,np.zeros((L-len(x),2),np.float32)])
        x=x[:L].copy(); a=int(att*SR); r=int(rel*SR)
        if a: x[:a]*=np.linspace(0,1,a)[:,None]
        x[-r:]*=np.linspace(1,0,r)[:,None]
        if cresc: x*=np.linspace(10**(cresc[0]/20),10**(cresc[1]/20),len(x))[:,None]
        x/= (np.abs(x).max()+1e-9); s.add(x,t,g_db)
    def chord(s,inst,ns,t,dur,g_db=-14,**k):
        for n in ns: s.note(inst,n,t,dur,g_db-3*np.log2(len(ns)),**k)
    def hit(s,f,t,g_db=-6,rev=False,cut=None):
        x=load(f'{V}/{f}').copy()
        if cut: x=x[:int(cut*SR)]; x[-2400:]*=np.linspace(1,0,2400)[:,None]
        if rev: x=x[::-1].copy()
        x/= (np.abs(x).max()+1e-9); s.add(x,t-(len(x)/SR if rev else 0),g_db)
    def reverb(s,rt=2.6,wet=0.32):
        n=int(rt*SR); tt=np.arange(n)/SR; rng=np.random.default_rng(3)
        ir=rng.standard_normal((n,2))*np.exp(-6.9*tt/rt)[:,None]
        b,a=ss.butter(2,6000,'low',fs=SR); ir=ss.lfilter(b,a,ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
        w=np.stack([ss.fftconvolve(s.bus[:,c],ir[:,c])[:s.N] for c in range(2)],1)
        s.bus=s.bus*(1-wet)+w*wet*1.4
