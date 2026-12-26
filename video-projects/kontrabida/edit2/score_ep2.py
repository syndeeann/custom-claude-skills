import json, numpy as np, soundfile as sf, sys
sys.path.insert(0,'.'); from orch import Score, SR
T=json.load(open('timeline.json')); st=lambda k:T[k][0]; du=lambda k:T[k][1]
L=sum(T['end'])+2.5; S=Score(L)
BEAT=60/84; E=BEAT/2; X=BEAT/4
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
# ---- 1. the villain tricks: a sly pizzicato motif in D minor, low pulse under it
p0=st('s01'); p1=st('s06')+0.6
motif=['D4','F4','A4','G#4','A4','F4','D4','C#4']
pulse('vlnpizz',motif,p0+0.3,p1,E,-17,-13,accent=8)
pulse('cbspic',['D2','D2','A1','A1'],p0+0.3,p1,BEAT,-15,-12,accent=2)
S.note('vctrem','D3',p0,st('s03')-p0,-24,att=1.0,rel=0.5)
S.hit(TSOFT,st('s01')+1.8,-10)                          # under "Dalawang milyon"
S.note('vla','A3',st('s02')+1.6,3.6,-20,att=0.6,rel=0.8)  # Liza's refusal: one held note of dignity
for t,n in [(st('s03')+1.0,'D5'),(st('s03')+1.15,'A5')]: S.note('vlnspic',n,t,0.15,-12,att=0.003,rel=0.1)   # the eye-roll
S.note('hn','D3',st('s05')+2.0,1.2,-14,att=0.05,rel=0.6)   # the pour
# ---- 2. the pity beat: the motif dies, a lonely violin over the champorado
c0=st('s06')+0.6
for n,dt,d in [('A4',0.0,1.4),('F4',1.4,1.0),('E4',2.4,1.6)]: S.note('vln',n,c0+dt,d,-15,att=0.4,rel=0.9)
for n,dt in [('D3',0.0),('A3',0.0),('C#3',2.4)]: S.note('pno',n,c0+dt,2.0,-19,att=0.005,rel=1.5)
# ---- 3. into the REWIND: reversed gong, hit on the card
S.hit(GONG,st('rewind')+0.1,-8,rev=True); S.hit(BD,st('title')+0.05,-5); S.hit(TIMP2,st('title')+0.05,-8)
# ---- 4. REWIND: heartbeat pulse, tremolo rising, horn when the powder goes in
r0=st('s07'); r1=st('s08hold')+du('s08hold')
for i in range(int((r1-r0)/BEAT)):
    t=r0+0.2+i*BEAT; S.note('cbspic','D2',t,0.2,-11,att=0.003,rel=0.15); S.note('cbspic','D2',t+0.22,0.2,-16,att=0.003,rel=0.15)
S.note('vctrem','D3',r0,r1-r0,-21,att=2.0,rel=0.4,cresc=(-8,0)); S.note('vla','D#4',r0+1.5,r1-r0-1.5,-25,att=2.5,rel=0.4,cresc=(-10,0))
S.note('pno','D2',r0+0.1,3,-15,att=0.005,rel=2.0)
S.note('hn','D2',st('s08')+3.0,3.0,-10,att=0.6,rel=0.8,cresc=(-10,0)); S.note('tuba','D2',st('s08')+3.0,3.0,-12,att=0.6,rel=0.8,cresc=(-10,0))
S.note('vlntrem','A5',st('s08hold'),du('s08hold'),-22,att=0.5,rel=0.5)
HIT(st('flash'),chord=('D2','D3','F3'))
# ---- 5. the clipping: Ana's theme on cello, tender piano
k0=st('s09')
for i,n in enumerate(['D4','F4','A4','D5','A4','F4']): S.note('pno',n,k0+0.3+i*E*1.5,1.4,-19,att=0.005,rel=1.1)
for n,dt,d in [('A3',0.3,1.2),('C4',1.5,0.8),('A#3',2.3,1.3),('A3',3.6,1.4)]: S.note('vc',n,k0+dt,d,-12,att=0.2,rel=0.8)
# ---- 6. the call: a mother's grief, sustained
c=st('s10'); S.note('vln','F5',c+0.5,4.5,-20,att=1.0,rel=1.2); S.note('vc','D3',c,5.0,-20,att=1.0,rel=1.2); S.note('vla','A3',c+1.0,4.0,-23,att=1.0,rel=1.2)
# ---- 7. the doorway: everything thins to an eerie high cluster and a low drone
d0=st('s11'); d1=st('s13')
S.note('vlntrem','D#6',d0,d1-d0,-26,att=1.0,rel=0.3); S.note('vlntrem','E6',d0+1.5,d1-d0-1.5,-28,att=1.0,rel=0.3)
S.note('cbtrem','D1',d0,d1-d0,-20,att=1.5,rel=0.3,cresc=(-8,0))
S.hit(TSOFT,d0+1.0,-12)                                  # "Ma."
# ---- 8. the statement: pulse builds under the names, hit on "Sa'yo, Ma."
sa=st('s12')+4.7
pulse('vcspic',['D3','D#3'],st('s12')+0.4,sa-0.6,E,-20,-10)
S.hit(ROLL,st('s12')+2.2,-11,cut=sa-0.6-st('s12')-2.2)
HIT(sa,big=True,chord=('D2','D3','G#3'))
# ---- 9. the kiss: tender menace, low piano on "Goodnight", far gong
k=st('s13'); S.note('vln','A5',k,6.5,-24,att=1.5,rel=1.5); S.note('vc','D3',k,7.0,-23,att=1.5,rel=1.5)
S.note('pno','D2',k+6.0,3,-12,att=0.005,rel=2.5); S.note('pno','G#2',k+6.0,3,-16,att=0.005,rel=2.5); S.hit(GONG,k+6.0,-15)
# ---- 10. the milk: heartbeat in the bass, then silence, then the last hit on the card
m0=st('s14'); m1=st('end')
for i,t in enumerate(np.arange(m0+0.3,m1-0.2,BEAT*0.95)):
    S.note('cbspic','D1',t,0.2,-13+i*0.4,att=0.003,rel=0.15); S.note('cbspic','D1',t+0.2,0.2,-18+i*0.4,att=0.003,rel=0.15)
S.note('vlntrem','D#5',m0,m1-m0,-24,att=1.5,rel=0.05,cresc=(-10,0))
HIT(st('end')+0.6,big=True,chord=('D2','D3','A3'))
S.reverb(2.8,0.33)
S.bus*=0.89/np.abs(S.bus).max()
sf.write('a/score.wav',S.bus,SR,subtype='FLOAT'); print('score',round(len(S.bus)/SR,1),'s')
