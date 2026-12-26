import subprocess as sp, json, os
R='/home/claude/kb3/raw'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W,H,FPS=1080,1920,24
RAIN="eq=brightness=-0.02:contrast=1.07:saturation=0.85,colorbalance=rs=-0.02:bs=0.04:rm=-0.01:bm=0.03"
COOL="eq=brightness=-0.03:contrast=1.06:saturation=0.62,colorbalance=rs=-0.04:bs=0.07:rm=-0.02:bm=0.05"
FOYER="eq=brightness=-0.02:contrast=1.05:saturation=0.92,colorbalance=rs=0.02:bs=-0.01"
DREAM="eq=brightness=0.01:contrast=0.97:saturation=0.8,colorbalance=rs=0.04:bs=-0.03,gblur=sigma=0.8"
HOTEL="eq=brightness=-0.02:contrast=1.08:saturation=0.9,colorbalance=rs=-0.01:bs=0.03"
FIN=f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.35,noise=alls=3:allf=t,format=yuv420p,fps={FPS}"
GLITCH="rgbashift=rh=-6:bh=6,noise=alls=18:allf=t"
def run(c): sp.run(c,check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
def enc(out): return ['-an','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r',str(FPS),out]
def dur(f): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]
def lut(src): return f"lut3d=file=luts/{src}.cube," if os.path.exists(f'luts/{src}.cube') else ''
def name_title(name,role,t0,t1):
    a=f"alpha='min(max((t-{t0})/0.3,0),1)*min(max(({t1}-t)/0.3,0),1)'"
    return (f"drawbox=x=60:y=ih*0.735:w=8:h=150:color=0xE8C46A@0.9:t=fill:enable='between(t,{t0},{t1})',"
            f"drawtext=fontfile={SERIF}:text='{name}':fontsize=56:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.7:x=90:y=h*0.735:{a},"
            f"drawtext=fontfile={SANS}:text='{role}':fontsize=42:fontcolor=white:borderw=3:bordercolor=black@0.7:x=92:y=h*0.735+86:{a}")
def label(txt,t1):
    return (f"drawbox=x=0:y=ih*0.12:w=iw:h=120:color=black@0.5:t=fill:enable='lt(t,{t1})',"
            f"drawtext=fontfile={SERIF}:text='{txt}':fontsize=46:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.12+30:enable='lt(t,{t1})'")
def clip(name,src,a,b,grade,extra='',zoom=0,pre='',speed=1):
    out=f'v/{len(segs):02d}_{name}.mp4'
    n=int((b-a)/speed*FPS)
    zp=f",zoompan=z='1+{zoom}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}" if zoom else ''
    sp_=f"setpts={1/speed}*(PTS-STARTPTS)" if speed!=1 else "setpts=PTS-STARTPTS"
    vf=f"trim={a}:{b},{sp_},{lut(src)}{grade}{','+pre if pre else ''},{FIN}{zp}{','+extra if extra else ''}"
    run(['ffmpeg','-y','-i',f'{R}/{src}.mp4','-vf',vf]+enc(out)); segs.append((name,out))
def hold(name,src,t,d,grade,extra='',pre=''):
    out=f'v/{len(segs):02d}_{name}.mp4'
    vf=(f"trim=start={t},setpts=PTS-STARTPTS,select=eq(n\\,0),{lut(src)}{grade}{','+pre if pre else ''},{FIN.replace(',fps=24','')},"
        f"loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB{','+extra if extra else ''},format=yuv420p")
    run(['ffmpeg','-y','-i',f'{R}/{src}.mp4','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append((name,out))
def white(d):
    out=f'v/{len(segs):02d}_flash.mp4'
    run(['ffmpeg','-y','-f','lavfi','-i',f'color=white:s={W}x{H}:r={FPS}:d={d}']+enc(out)); segs.append(('flash',out))

# ---- Part 1: palayasin (present, rain) ----
clip('s01','ep3-01-take1',1.45,4.0,RAIN)                                   # VP3a lands as the suitcase hits
clip('s02','ep3-02-take2',0.5,3.6,RAIN,extra=name_title('DOÑA CELIA','ang biyenan',0.3,3.0),zoom=0.10)
clip('s03','ep3-03-take1',1.75,4.95,RAIN,extra=name_title('LIZA','ang bagong asawa ni Miguel',0.2,3.0),zoom=0.04)
clip('s04','ep3-04-take1',1.7,5.65,RAIN,zoom=0.05)
clip('s06','ep3-06-take2',0.0,6.04,FOYER,extra=name_title('MANANG PINING','ang kasambahay',2.2,5.4))
# back to Liza in the rain: freeze, glitch, REWIND — LIZA
hold('s04freeze','ep3-04-take1',5.6,0.7,RAIN,"hue=s='1-0.7*min(t/0.4,1)',eq=brightness='-0.1*min(t/0.5,1)':eval=frame,"+GLITCH)
hold('title','ep3-08-take2',0.2,1.3,COOL,
     "eq=brightness=-0.3,drawbox=x=0:y=ih*0.40:w=iw:h=250:color=black@0.55:t=fill,"
     f"drawtext=fontfile={FONT}:text='◀◀ REWIND':fontsize=128:fontcolor=0xFF4B4B:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.40+28,"
     f"drawtext=fontfile={FONT}:text='LIZA':fontsize=64:fontcolor=white:x=(w-tw)/2:y=h*0.40+168")
# ---- REWIND: Liza's side ----
clip('s08a','ep3-08-take2',0.0,2.35,COOL,zoom=0.04)
clip('brooch','ep3-08-take2',1.2,2.2,COOL,pre='crop=300:533:205:780',extra=label('NAKATAGONG MIKROPONO',1.0),zoom=0.06)
clip('s08b','ep3-08-take2',3.35,5.75,COOL,zoom=0.03)
clip('toast','ep1-10-take1',1.9,2.4,DREAM,extra=GLITCH)                  # the poisoned toast, Ep 1
clip('s09','ep3-09-take1',0.2,4.9,DREAM,zoom=0.05)
clip('clipping','ep2-09-take1',4.4,5.9,COOL,pre='crop=540:960:90:320',zoom=0.08)   # Ana's clipping, Ep 2
white(0.083)
# ---- Part 2: magkakampi, and the last twist (present) ----
clip('s11','ep3-11-take2',0.0,5.5,RAIN)
clip('s12','ep3-12-take1',0.2,6.0,RAIN)
clip('s14','ep3-14-take2',1.6,6.04,HOTEL,extra=name_title('MIGUEL','anak ni Celia, asawa ni Liza',0.3,3.0),zoom=0.05)
clip('s15','ep3-15-take1',0.8,4.2,HOTEL)
clip('seaflash','ep2-09-take1',4.6,5.35,COOL,pre='crop=200:356:385:924,hflip,vflip',extra="hue=s=0.35,"+GLITCH,zoom=0.08)   # Ana's 'nalunod' clipping under "dagat sa Batangas"
clip('s15b','ep3-15-take1',4.95,5.9,HOTEL)
clip('s16','ep3-16-take1',0.0,4.0,HOTEL,extra=name_title('ANA','unang asawa ni Miguel, \"nalunod\" 2023',2.3,5.0).replace("enable='between(t,2.3,5.0)'","enable='gte(t,2.3)'").replace("min(max((5.0-t)/0.3,0),1)","1"))
run(['ffmpeg','-y','-ss','3.95','-i',f'{R}/ep3-16-take1.mp4','-frames:v','1','-vf',f"{lut('ep3-16-take1')}{HOTEL},{FIN.replace(',fps=24','')}",'v/lastframe.png'])
out=f'v/{len(segs):02d}_end.mp4'; d=2.6
vf=(f"loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB,hue=s='1-0.6*min(t/0.6,1)',"
    f"eq=brightness='-0.14*min(t/0.8,1)':eval=frame,vignette=PI/3.5,"
    f"drawtext=fontfile={SERIF}:text='KONTRABIDA':fontsize=92:fontcolor=0xE8C46A:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.70:alpha='min(max((t-0.5)/0.4,0),1)',"
    f"drawtext=fontfile={FONT}:text='Itutuloy...':fontsize=70:fontcolor=white:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.70+120:alpha='min(max((t-0.9)/0.4,0),1)',format=yuv420p")
run(['ffmpeg','-y','-i','v/lastframe.png','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append(('end',out))
with open('v/list.txt','w') as f:
    for _,o in segs: f.write(f"file '{os.path.abspath(o)}'\n")
starts={}; t=0
for n,o in segs: d=dur(o); starts[n]=(t,d); t+=d
json.dump(starts,open('timeline.json','w'),indent=1); print('picture',round(t,2),'s')
