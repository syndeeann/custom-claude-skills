import json
T=json.load(open('timeline.json')); st=lambda k:T[k][0]
def at(seg,src_in,t): return st(seg)+t-src_in
L=[('Dia',st('s01')+0.08,st('s01')+1.3,"Lumayas ka!"),
   ('Dia',at('s02',.5,.9),at('s02',.5,3.5),"Wala kang lugar\\Nsa bahay na 'to!"),
   ('Dia',at('s03',1.75,2.98),at('s03',1.75,4.9),"Saan po ako pupunta?"),
   ('Dia',at('s04',1.7,2.2),at('s04',1.7,4.7),"Bus ticket at pera."),
   ('Dia',at('s04',1.7,4.86),at('s04',1.7,5.62),"Tumakbo ka."),
   ('Dia',at('s06',0,1.94),at('s06',0,4.15),"Ma'am, 'yan na\\Nang pinakamagandang"),
   ('Dia',at('s06',0,4.2),at('s06',0,6.04),"kontrabida scene\\Nna napanood ko."),
   ('Dia',at('s08b',3.35,3.55),at('s08b',3.35,5.7),"Siya pa ang\\Nnagtatanggol sa'kin."),
   ('Inner',st('s09')+0.25+0.15,st('s09')+0.25+1.6,"Hindi ko iinumin."),
   ('Inner',st('s09')+0.25+1.73,st('s09')+0.25+3.45,"Gusto ko lang makita\\Nniya akong uminom."),
   ('Inner',st('s09')+3.9+0.16,st('s09')+3.9+2.2,"Pinakasalan ko siya\\Npara sa ate ko."),
   ('Dia',at('s11',0,0.02),at('s11',0,3.25),"Ma, hindi n'yo ako\\Nkailangang iligtas."),
   ('Dia',at('s11',0,3.66),at('s11',0,5.45),"Kailangan ko\\Nkayong kakampi."),
   ('Dia',at('s12',.2,.5),at('s12',.2,2.4),"Sino ka ba talaga?"),
   ('Dia',at('s12',.2,2.78),at('s12',.2,4.4),"Kapatid ni Ana."),
   ('Dia',at('s14',1.6,3.1),at('s14',1.6,4.25),"Alam na nilang dalawa."),
   ('Dia',at('s14',1.6,4.3),at('s14',1.6,6.04),"Si Mama,\\Nat ang kapatid mo."),
   ('Dia',at('s15',.8,1.28),at('s15',.8,3.3),"Edi gaya ng dati."),
   ('Dia',at('s15',.8,3.44),at('s15',.8,5.85),"Malalim pa naman\\Nang dagat sa Batangas.")]
hdr=open('/home/claude/kb2/ep2_caps.ass').read().split('[Events]')[0]
def ts(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
with open('ep3_caps.ass','w') as f:
    f.write(hdr+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    for sty,a,b,tx in L: f.write(f"Dialogue: 0,{ts(a)},{ts(b)},{sty},,0,0,0,,{{\\fad(80,120)}}{tx}\n")
prev=0
for sty,a,b,tx in L: assert a>=prev-0.01,(tx,a,prev); prev=b
print('captions ok')
