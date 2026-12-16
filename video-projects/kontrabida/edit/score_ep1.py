import json, numpy as np, soundfile as sf, sys
sys.path.insert(0,'.'); from orch import Score, SR
T=json.load(open('timeline.json')); st=lambda k:T[k][0]; du=lambda k:T[k][1]
L=sum(T['end'])+2.5; S=Score(L)
BEAT=60/72; E=BEAT/2; X=BEAT/4
TIMP='Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum.wav'; TIMP2='Percussion/Timpani/Timpani2_Hit_v4_rr1_Sum.wav'
TSOFT='Percussion/Timpani/Timpani2_Hit_v1_rr1_Sum.wav'
ROLL='Percussion/Timpani/Rolls/Timpani1_Roll_v5_rr1_Sum.wav'
BD='Percussion/BDrumNewhit_v7_rr1_Sum.wav'; GONG='Miscellania Raw/Misc 1/cymb_gong.wav'
def HIT(t,big=False,chord=('A1','A2','E3')):
    S.hit(TIMP,t,-3); S.hit(BD,t,-2 if big else -5); S.hit(GONG,t,-7 if big else -12)
    S.note('tuba',chord[0],t,0.9,-5,att=0.01,rel=1.3); S.note('tbn',chord[1],t,0.9,-7,att=0.01,rel=1.3)
    S.note('cb',chord[0],t,1.0,-6,att=0.01,rel=1.6); S.note('vc',chord[1],t,1.0,-7,att=0.01,rel=1.6)
    if big: S.note('hn',chord[1],t,1.3,-7,att=0.02,rel=1.6); S.note('vla',chord[2],t,1.3,-9,att=0.01,rel=1.6); S.note('vln',chord[2].replace('3','4'),t,1.3,-11,att=0.01,rel=1.6)
def pulse(inst,notes,t0,t1,step,g0,g1,accent=4):
    # driving ostinato; crescendo from g0 to g1 dB, accent every `accent` notes
    n=int((t1-t0)/step)
    for i in range(n):
        g=g0+(g1-g0)*i/max(1,n-1)+(3 if i%accent==0 else 0)
        S.note(inst,notes[i%len(notes)],t0+i*step,step*0.9,g,att=0.003,rel=0.12)
def chords(prog,t0,dur,g=-15):
    for i,(lo,mid,top) in enumerate(prog):
        t=t0+i*dur
        S.note('cb',lo[0],t,dur+0.3,g,att=0.4,rel=1.0); S.note('vc',lo[1],t,dur+0.3,g,att=0.4,rel=1.0)
        S.chord('vla',list(mid),t,dur+0.3,g-1,att=0.5,rel=1.0); S.note('vln',top,t,dur+0.3,g-2,att=0.5,rel=1.0)
AM=(('A1','A2'),('E3','C4'),'E4'); FM=(('F1','F2'),('C3','A3'),'C4'); CM=(('C2','C3'),('G3','E4'),'G4'); GM=(('G1','G2'),('D3','B3'),'D4')
DM=(('D2','D3'),('A3','F4'),'D5'); EM=(('E1','E2'),('B3','G#4'),'E5')
# ---- 1. cold open: roll into the throw, pulse, the slap
f=st('flash'); S.hit(ROLL,0,-9,cut=f)
S.note('vctrem','A2',0,f,-15,att=0.5,rel=0.05,cresc=(-12,0)); S.note('cbtrem','A1',0,f,-15,att=0.5,rel=0.05,cresc=(-12,0))
HIT(f)
slap=st('s02')+1.5
pulse('vcspic',['A2'],f+0.15,slap-0.05,E,-16,-9)
pulse('cbspic',['A1'],f+0.15,slap-0.05,BEAT,-14,-8,accent=1)
S.note('vlntrem','E5',st('s02'),slap-st('s02'),-18,att=0.3,rel=0.05,cresc=(-10,0))
HIT(slap,big=True)
# ---- 2. the verdict: low pulse under Celia, tension pad
v0=st('s03'); v1=st('s04')
pulse('vcspic',['A2','A2','A2','A#2'],v0+0.2,v1-0.2,E,-20,-14)
S.note('cbtrem','A1',v0,v1-v0,-17,att=0.8,rel=0.5,cresc=(-6,0))
S.note('vln','E5',v0+0.6,v1-v0-0.6,-22,att=1.2,rel=0.6)
S.hit(TIMP2,v1-0.35,-11)
# ---- 3. heartbreak theme: slow-mo embrace + Liza's tears
h0=st('s04'); h1=st('s06')
chords([AM,FM,CM,GM],h0,(h1-h0)/4+0.1,-14)
for n,dt,d in [('E5',0.1,1.2),('D5',1.3,0.8),('C5',2.1,1.4),('B4',3.5,0.9),('A4',4.4,0.7)]:
    S.note('vln',n,h0+dt,d,-12,att=0.25,rel=0.9)
for n,dt in [('A4',0.1),('E4',0.9),('C5',2.1),('G4',3.0),('B4',3.5)]: S.note('pno',n,h0+dt,1.6,-16,att=0.005,rel=1.3)
# ---- 4. titas: pulse returns softly (humiliation spreads), high tremolo
t0=st('s06'); t1=st('s07')
pulse('vcspic',['A2','C3','A2','E3'],t0+0.3,t1,E,-22,-17)
S.note('vlntrem','A5',t0,t1-t0,-25,att=0.8,rel=0.3)
# ---- 5. walk-away: build to the freeze, silence, reversed gong into the title
w0=st('s07'); w1=st('s07freeze')
pulse('vcspic',['A2'],w0,w1,X,-14,-6); pulse('vlnspic',['E4'],w0,w1,X,-18,-8)
S.hit(ROLL,w0,-9,cut=w1-w0); S.note('cbtrem','A1',w0,w1-w0,-12,att=0.2,rel=0.05,cresc=(-12,0))
HIT(w1,big=True)
S.hit(GONG,st('title')+0.05,-7,rev=True); S.hit(BD,st('title')+0.05,-6)
# ---- 6. REWIND: heartbeat pulse, cluster, horn on the poison, accelerate into the strike
r0=st('s08'); strike=st('s12')+1.1
for i in range(int((st('s11')-r0)/BEAT)):
    t=r0+0.2+i*BEAT; S.note('cbspic','A1',t,0.2,-11,att=0.003,rel=0.15); S.note('cbspic','A1',t+0.22,0.2,-16,att=0.003,rel=0.15)
S.note('vctrem','A2',r0,strike-r0,-20,att=2.0,rel=0.1,cresc=(-8,0)); S.note('vla','A#3',r0+1,strike-r0-1,-24,att=2.5,rel=0.1,cresc=(-10,0))
S.note('pno','A2',r0+0.1,3,-14,att=0.005,rel=2.0); S.note('pno','E3',r0+2.6,3,-18,att=0.005,rel=2.0)
S.note('hn','A1',st('s09'),du('s09')+0.5,-8,att=0.6,rel=0.6,cresc=(-10,0)); S.note('tuba','A1',st('s09'),du('s09')+0.5,-11,att=0.6,rel=0.6,cresc=(-10,0))
S.note('vlntrem','E5',st('s10'),du('s10'),-21,att=1.0,rel=0.4); S.note('vlntrem','F5',st('s10')+2,du('s10')-2,-23,att=1.0,rel=0.4)
a0=st('s11')
pulse('vcspic',['A2','A#2'],a0,strike-0.05,X,-17,-6); pulse('vlnspic',['A4','A#4'],a0+1.5,strike-0.05,X,-20,-8)
S.hit(ROLL,a0,-9,cut=strike-a0)
HIT(strike,big=True,chord=('A1','A2','C4')); S.hit(TIMP2,st('s12')+3.5,-5); S.hit(GONG,st('s12')+3.5,-11)
# ---- 7. the whisper: everything drops, eerie high strings
w=st('s13'); S.note('vln','E5',w,du('s13'),-22,att=1.0,rel=1.2); S.note('vln','F5',w+2.6,du('s13')-2.6,-25,att=1.0,rel=1.2); S.note('vc','A2',w,du('s13'),-24,att=1.0,rel=1.2)
# ---- 8. backstage: tender exhale, no comedy
b0=st('s14')
for n,dt in [('C4',0.3),('E4',0.3),('G4',0.3),('A3',3.6),('C4',3.6),('E4',3.6)]: S.note('pno',n,b0+dt,2.8,-21,att=0.005,rel=1.6)
S.note('vc','A2',b0+3.6,3.0,-21,att=1.0,rel=1.5)
# ---- 9. Kontrabida theme on cello over Ana's photo, swell into the vow, the final hit
k0=st('s15photo')
for i,n in enumerate(['A3','C4','E4','A4','E4','C4','A3','C4']): S.note('pno',n,k0+i*E*1.4,1.4,-18,att=0.005,rel=1.1)
for n,dt,d in [('A3',0.2,1.2),('C4',1.4,0.8),('B3',2.2,1.3),('E3',3.5,1.6),('A3',5.1,1.0),('C4',6.1,0.8),('D4',6.9,1.0)]:
    S.note('vc',n,k0+dt,d,-11,att=0.2,rel=0.8)
S.note('cb','A1',k0,6.3,-16,att=1.0,rel=0.6)
tv=st('s16'); libing=tv+3.75
chords([DM],tv,3.75,-13)
S.note('vc','E4',tv+0.2,3.5,-12,att=0.3,rel=0.2,cresc=(-10,0)); S.note('vlntrem','E5',tv+1.4,2.35,-14,att=0.3,rel=0.05,cresc=(-14,0))
S.hit(ROLL,tv+1.2,-8,cut=2.55)
HIT(libing,big=True,chord=('E1','E2','B3'))
# ---- 10. ending: the shattered glass, last hit on the card
S.note('vln','E5',st('s17'),du('s17')+1.6,-21,att=0.8,rel=1.5); S.note('pno','A1',st('s17')+0.1,3,-13,att=0.005,rel=2.5)
HIT(st('end')+0.1,big=True)
S.reverb(2.8,0.33)
S.bus*=0.89/np.abs(S.bus).max()
sf.write('a/score.wav',S.bus,SR,subtype='FLOAT'); print('score',round(len(S.bus)/SR,1),'s')
