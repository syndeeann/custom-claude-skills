import json, numpy as np, soundfile as sf, sys
sys.path.insert(0,'.'); from orch import Score, SR
T=json.load(open('timeline.json')); st=lambda k:T[k][0]; du=lambda k:T[k][1]
L=sum(T['end'])+2; S=Score(L)
TIMP='Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum.wav'; TIMP2='Percussion/Timpani/Timpani2_Hit_v4_rr1_Sum.wav'
ROLL='Percussion/Timpani/Rolls/Timpani1_Roll_v5_rr1_Sum.wav'
BD='Percussion/BDrumNewhit_v7_rr1_Sum.wav'; GONG='Miscellania Raw/Misc 1/cymb_gong.wav'; CYT='Miscellania Raw/Misc 1/cymb_timp.wav'
def HIT(t,big=False,chord=('A1','A2','E3')):
    S.hit(TIMP,t,-4); S.hit(BD,t,-3 if big else -6); S.hit(GONG,t,-8 if big else -13)
    S.note('tuba',chord[0],t,0.9,-6,att=0.01,rel=1.2); S.note('tbn',chord[1],t,0.9,-8,att=0.01,rel=1.2)
    S.note('cb',chord[0],t,1.0,-7,att=0.01,rel=1.5); S.note('vc',chord[1],t,1.0,-8,att=0.01,rel=1.5)
    if big: S.note('hn',chord[1],t,1.2,-8,att=0.02,rel=1.5); S.note('vla',chord[2],t,1.2,-10,att=0.01,rel=1.5)
# 1 cold open: roll into the throw, hit on throw, bigger hit on slap
f=st('flash'); S.hit(ROLL,0.0,-10,cut=f); 
S.note('vctrem','A2',0,f,-16,att=0.6,rel=0.05,cresc=(-12,0)); S.note('cbtrem','A1',0,f,-16,att=0.6,rel=0.05,cresc=(-12,0))
HIT(f); slap=st('s01b')+1.25; HIT(slap,big=True)
# 2 verdict + defence: low tremolo pedal, thin high violin, soft timp on Miguel
S.note('cbtrem','A1',st('s03'),du('s03')+du('s04'),-17,att=1.0,rel=1.5,cresc=(-6,0))
S.note('vctrem','E2',st('s03'),du('s03')+du('s04'),-18,att=1.0,rel=1.5,cresc=(-6,0))
S.note('vln','E5',st('s03')+0.5,du('s03')+du('s04')-0.5,-24,att=1.5,rel=1.5)
S.hit(TIMP2,st('s04'),-14)
# 3 heartbreak theme under Liza: Am -> F -> C -> G, violin melody
t=st('s05'); b=1.9
for i,(lo,mid,top) in enumerate([(('A1','A2'),('E3','C4'),'E4'),(('F1','F2'),('C3','A3'),'C4'),(('C2','C3'),('G3','E4'),'G4'),(('G1','G2'),('D3','B3'),'D4')]):
    tt=t+i*b; S.note('cb',lo[0],tt,b+0.3,-15,att=0.4,rel=1.2); S.note('vc',lo[1],tt,b+0.3,-15,att=0.4,rel=1.2)
    S.chord('vla',list(mid),tt,b+0.3,-16,att=0.5,rel=1.2); S.note('vln',top,tt,b+0.3,-17,att=0.5,rel=1.2)
for n,dt in [('E5',0.2),('D5',2.1),('C5',3.9),('B4',5.8)]: S.note('vln',n,t+dt,1.9,-15,att=0.35,rel=1.0)
S.note('pno','A4',t+0.25,2,-18,att=0.005,rel=1.5); S.note('pno','E4',t+1.2,2,-20,att=0.005,rel=1.5)
# 4 titas: low tension tremolo, no comedy
S.note('vctrem','A2',st('s06')+1.2,du('s06')-1.0,-22,att=1.2,rel=1.0)
# 5 walk-away: rising tremolo to the freeze, hit, reversed gong into the title
t=st('s07'); d=du('s07')
S.note('vlntrem','E4',t,d,-16,att=0.2,rel=0.05,cresc=(-18,0)); S.note('vctrem','A2',t,d,-15,att=0.2,rel=0.05,cresc=(-18,0)); S.note('cbtrem','A1',t,d,-15,att=0.2,rel=0.05,cresc=(-18,0))
S.hit(ROLL,t,-12,cut=d); HIT(st('s07freeze'),big=True)
S.hit(GONG,st('title')+0.05,-8,rev=True)
# 6 REWIND suspense: minor-second cluster, horn swell on the packet, eerie violins on the toast, build to the real splash
t0=st('s08'); t1=st('s12')
S.note('cbtrem','A1',t0,t1-t0,-18,att=2.0,rel=0.2,cresc=(-8,0)); S.note('vctrem','A2',t0,t1-t0,-19,att=2.0,rel=0.2,cresc=(-8,0))
S.note('vla','A#3',t0+1.0,t1-t0-1.0,-24,att=2.5,rel=0.2,cresc=(-10,0))
S.note('pno','A2',t0+0.1,3,-14,att=0.005,rel=2.0)
S.note('hn','A1',st('s09'),du('s09')+0.6,-9,att=0.6,rel=0.6,cresc=(-10,0)); S.note('tuba','A1',st('s09'),du('s09')+0.6,-12,att=0.6,rel=0.6,cresc=(-10,0))
S.note('vlntrem','E5',st('s10'),du('s10'),-22,att=1.0,rel=0.5); S.note('vlntrem','F5',st('s10')+2.0,du('s10')-2.0,-24,att=1.0,rel=0.5)
S.hit(ROLL,st('s11'),-9,cut=du('s11')+1.1); S.note('vlntrem','A4',st('s11'),du('s11'),-15,att=0.3,rel=0.05,cresc=(-16,0))
HIT(st('s12')+1.1,big=True,chord=('A1','A2','C4')); S.hit(TIMP2,st('s12')+3.5,-6); S.hit(GONG,st('s12')+3.5,-12)
S.note('vln','E5',st('s13'),du('s13'),-24,att=1.5,rel=1.5); S.note('vln','F5',st('s13')+3.0,du('s13')-3.0,-27,att=1.5,rel=1.5)
# 7 backstage: almost silent; one soft cello note for the hollow reply
S.note('vc','A2',st('s14')+3.8,3.0,-24,att=1.2,rel=1.5)
# 8 elegy: piano arpeggio on Ana's photo, cello line, swell to the vow; final hit on "libing"
t=st('s15photo')
for i,n in enumerate(['A3','C4','E4','A4','E4','C4']): S.note('pno',n,t+i*0.55,1.6,-16,att=0.005,rel=1.2)
for n,dt,d in [('E3',0.2,2.4),('D3',2.6,2.0),('C3',4.6,2.0),('B2',6.6,2.2)]: S.note('vc',n,t+dt,d,-14,att=0.4,rel=1.0)
S.note('cb','A1',t,6.4,-17,att=1.0,rel=1.0)
tv=st('s16'); hitt=tv+3.75
for (lo,mid,top) in [(('D2','D3'),('A3','F4'),'D5')]: 
    S.note('cb',lo[0],tv,3.75,-14,att=0.6,rel=0.1,cresc=(-12,0)); S.note('vc',lo[1],tv,3.75,-14,att=0.6,rel=0.1,cresc=(-12,0))
    S.chord('vla',list(mid),tv,3.75,-15,att=0.6,rel=0.1,cresc=(-12,0)); S.note('vln',top,tv,3.75,-15,att=0.6,rel=0.1,cresc=(-12,0))
S.note('vlntrem','E5',tv+1.5,2.25,-15,att=0.3,rel=0.05,cresc=(-14,0)); S.hit(ROLL,tv+1.2,-9,cut=2.55)
HIT(hitt,big=True,chord=('E1','E2','B3'))
# 9 ending: eerie high violins over the shattered glass, last hit on the card
S.note('vln','E5',st('s17'),du('s17')+1.0,-22,att=1.0,rel=1.5); S.note('pno','A1',st('s17')+0.2,3,-14,att=0.005,rel=2.5)
HIT(st('end')+0.1,big=True)
S.reverb(2.8,0.34)
pk=np.abs(S.bus).max(); S.bus*=0.89/pk
sf.write('a/score.wav',S.bus,SR,subtype='FLOAT'); print('score',round(len(S.bus)/SR,1),'s')
