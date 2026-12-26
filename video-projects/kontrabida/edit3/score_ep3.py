import json, numpy as np, soundfile as sf, sys
sys.path.insert(0,'.'); from orch import Score, SR
T=json.load(open('timeline.json')); st=lambda k:T[k][0]; du=lambda k:T[k][1]
L=sum(T['end'])+2.5; S=Score(L)
BEAT=60/80; E=BEAT/2
TIMP='Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum.wav'; TIMP2='Percussion/Timpani/Timpani2_Hit_v4_rr1_Sum.wav'
TSOFT='Percussion/Timpani/Timpani2_Hit_v1_rr1_Sum.wav'
ROLL='Percussion/Timpani/Rolls/Timpani1_Roll_v5_rr1_Sum.wav'
BD='Percussion/BDrumNewhit_v7_rr1_Sum.wav'; GONG='Miscellania Raw/Misc 1/cymb_gong.wav'
def HIT(t,big=False,chord=('D2','D3','A3')):
    S.hit(TIMP,t,-3); S.hit(BD,t,-3 if big else -6); S.hit(GONG,t,-8 if big else -13)
    S.note('tuba',chord[0],t,0.9,-6,att=0.01,rel=1.3); S.note('tbn',chord[1],t,0.9,-8,att=0.01,rel=1.3)
    S.note('cb',chord[0],t,1.0,-6,att=0.01,rel=1.6); S.note('vc',chord[1],t,1.0,-8,att=0.01,rel=1.6)
    if big: S.note('hn',chord[1],t,1.3,-7,att=0.02,rel=1.6); S.note('vla',chord[2],t,1.3,-9,att=0.01,rel=1.6)
def pulse(inst,notes,t0,t1,step,g0,g1,accent=4):
    n=int((t1-t0)/step)
    for i in range(n):
        g=g0+(g1-g0)*i/max(1,n-1)+(3 if i%accent==0 else 0)
        S.note(inst,notes[i%len(notes)],t0+i*step,step*0.9,g,att=0.003,rel=0.12)
# ---- 1. thrown out: the suitcase lands on a hit, a driving string pulse under the shouting
HIT(st('s01')+0.12,big=True,chord=('D2','D3','F3'))
p0=st('s01')+0.3; p1=st('s04')
pulse('vcspic',['D3','D3','C#3','D3'],p0,p1,E,-17,-10,accent=4)
pulse('cbspic',['D2','A1'],p0,p1,BEAT,-14,-10,accent=2)
S.note('vlntrem','A5',st('s02'),p1-st('s02'),-26,att=1.0,rel=0.3,cresc=(-8,0))
S.note('hn','D3',st('s03')+0.4,2.6,-16,att=0.4,rel=0.6)                    # "Saan po ako pupunta?"
# ---- 2. the whisper: everything drops away, one high held note
w0=st('s04'); S.note('vlntrem','D6',w0+0.2,du('s04')-0.2,-30,att=0.8,rel=0.4)
S.note('vc','D3',w0+0.2,du('s04'),-26,att=1.0,rel=0.6)
# ---- 3. behind the door: the villain was acting; a mother's grief, tender
c0=st('s06')
for n,dt,d in [('F4',0.6,1.6),('E4',2.2,1.2),('D4',3.4,2.4)]: S.note('vln',n,c0+dt,d,-16,att=0.4,rel=1.0)
for n,dt in [('D3',0.4),('A3',0.4),('A#2',2.2),('A2',3.4)]: S.note('pno',n,c0+dt,2.2,-19,att=0.005,rel=1.6)
S.note('vla','A3',c0+0.4,5.4,-22,att=1.0,rel=1.0)
# ---- 4. into the REWIND: reversed gong, hit on the card
S.hit(GONG,st('s04freeze')+0.05,-9,rev=True); S.hit(BD,st('title')+0.05,-5); S.hit(TIMP2,st('title')+0.05,-8)
# ---- 5. REWIND, Liza's side: cold pulse, tremolo rising; Ana's theme on the clipping
r0=st('s08a'); r1=st('flash')
for i in range(int((st('toast')-r0)/BEAT)):
    t=r0+0.3+i*BEAT; S.note('cbspic','D2',t,0.2,-12,att=0.003,rel=0.15); S.note('cbspic','D2',t+0.22,0.2,-17,att=0.003,rel=0.15)
S.note('vctrem','D3',r0,r1-r0,-22,att=2.0,rel=0.4,cresc=(-8,0))
S.note('vlnspic','A5',st('brooch')+0.05,0.15,-13,att=0.003,rel=0.1); S.note('vlnspic','D6',st('brooch')+0.2,0.15,-14,att=0.003,rel=0.1)
k0=st('s09')
for i,n in enumerate(['D4','F4','A4','D5','A4','F4']): S.note('pno',n,k0+0.3+i*E*1.5,1.4,-20,att=0.005,rel=1.1)
for n,dt,d in [('A3',0.3,1.2),('C4',1.5,0.8),('A#3',2.3,1.3),('A3',3.6,1.6),('D3',st('clipping')-k0,1.6)]: S.note('vc',n,k0+dt,d,-12,att=0.2,rel=0.8)
S.note('hn','D3',st('clipping'),1.5,-12,att=0.3,rel=0.6)
HIT(st('flash'),chord=('D2','D3','F3'))
# ---- 6. allies: warm held strings, a first major colour
a0=st('s11'); a1=st('s12')+2.3
S.note('vc','D3',a0,a1-a0,-21,att=1.2,rel=0.8); S.note('vla','F#3',a0+0.6,a1-a0-0.6,-24,att=1.2,rel=0.8)
S.note('vln','A4',a0+1.2,a1-a0-1.2,-24,att=1.5,rel=0.8)
# "Kapatid ni Ana.": the hush, then a low hit under her hand rising to her mouth
S.hit(TSOFT,st('s12')+3.7,-8); S.note('pno','D2',st('s12')+3.7,3,-13,att=0.005,rel=2.5); S.note('pno','G#2',st('s12')+3.7,3,-17,att=0.005,rel=2.5)
# ---- 7. the watcher and the woman: menace builds to nothing
m0=st('s14'); m1=st('s16')
S.note('cbtrem','D1',m0,m1-m0,-20,att=1.5,rel=0.2,cresc=(-8,0))
for i,t in enumerate(np.arange(m0+0.4,m1-0.3,BEAT)):
    S.note('cbspic','D1',t,0.2,-15+i*0.35,att=0.003,rel=0.15); S.note('cbspic','D1',t+0.2,0.2,-20+i*0.35,att=0.003,rel=0.15)
S.note('vlntrem','D#5',st('s15'),m1-st('s15'),-25,att=1.5,rel=0.05,cresc=(-10,0))
# ---- 8. Ana: silence, then one deep drum, ringing into the card
HIT(st('s16')+2.25,big=True,chord=('D2','D3','A3'))
S.reverb(2.8,0.33)
S.bus*=0.89/np.abs(S.bus).max()
sf.write('a/score.wav',S.bus,SR,subtype='FLOAT'); print('score',round(len(S.bus)/SR,1),'s')
