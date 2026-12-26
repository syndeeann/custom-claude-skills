import subprocess as sp, json, os
R='/home/claude/kb2/raw'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
W,H,FPS=1080,1920,24
WARM="eq=brightness=-0.02:contrast=1.06:saturation=1.03,colorbalance=rs=0.04:bs=-0.04:rm=0.02:bm=-0.03"
COOL="eq=brightness=-0.03:contrast=1.06:saturation=0.62,colorbalance=rs=-0.04:bs=0.07:rm=-0.02:bm=0.05"
NIGHT="eq=contrast=1.05:saturation=0.97,colorbalance=rs=0.02:bs=-0.01"
FIN=f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.35,noise=alls=3:allf=t,format=yuv420p,fps={FPS}"
def run(c): sp.run(c,check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
def enc(out): return ['-an','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r',str(FPS),out]
def dur(f): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]
def lut(src): return f"lut3d=file=luts/{src}.cube," if os.path.exists(f'luts/{src}.cube') else ''
def clip(name,src,a,b,grade,extra='',zoom=0):
    out=f'v/{len(segs):02d}_{name}.mp4'
    zp=f",zoompan=z='1+{zoom}*on/{int((b-a)*FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}" if zoom else ''
    vf=f"trim={a}:{b},setpts=PTS-STARTPTS,{lut(src)}{grade}{','+extra if extra else ''},{FIN}{zp}"
    run(['ffmpeg','-y','-i',f'{R}/{src}.mp4','-vf',vf]+enc(out)); segs.append((name,out))
def hold(name,src,t,d,grade,extra=''):
    out=f'v/{len(segs):02d}_{name}.mp4'
    vf=(f"trim=start={t},setpts=PTS-STARTPTS,select=eq(n\\,0),{lut(src)}{grade},{FIN.replace(',fps=24','')},"
        f"loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB{','+extra if extra else ''},format=yuv420p")
    run(['ffmpeg','-y','-i',f'{R}/{src}.mp4','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append((name,out))
def white(d):
    out=f'v/{len(segs):02d}_flash.mp4'
    run(['ffmpeg','-y','-f','lavfi','-i',f'color=white:s={W}x{H}:r={FPS}:d={d}']+enc(out)); segs.append(('flash',out))

# ---- Part 1: the villain tricks (day, present) ----
clip('s01','ep2-01-take1',0.8,6.0,WARM,extra="drawbox=x=60:y=ih*0.735:w=8:h=150:color=0xE8C46A@0.9:t=fill:enable='between(t,0.6,3.6)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='DOÑA CELIA':fontsize=56:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.7:x=90:y=h*0.735:alpha='min(max((t-0.6)/0.3,0),1)*min(max((3.6-t)/0.3,0),1)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='ang biyenan':fontsize=42:fontcolor=white:borderw=3:bordercolor=black@0.7:x=92:y=h*0.735+86:alpha='min(max((t-0.6)/0.3,0),1)*min(max((3.6-t)/0.3,0),1)'")
clip('s02','ep2-02-take1',0.2,6.0,WARM,extra="drawbox=x=60:y=ih*0.735:w=8:h=150:color=0xE8C46A@0.9:t=fill:enable='between(t,0.3,3.6)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='LIZA':fontsize=56:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.7:x=90:y=h*0.735:alpha='min(max((t-0.3)/0.3,0),1)*min(max((3.6-t)/0.3,0),1)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='ang bagong asawa ni Miguel':fontsize=42:fontcolor=white:borderw=3:bordercolor=black@0.7:x=92:y=h*0.735+86:alpha='min(max((t-0.3)/0.3,0),1)*min(max((3.6-t)/0.3,0),1)'",zoom=0.05)
clip('s03','ep2-03-take1',0.2,4.0,WARM,extra="drawbox=x=60:y=ih*0.735:w=8:h=150:color=0xE8C46A@0.9:t=fill:enable='between(t,0.4,3.4)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='MANANG PINING':fontsize=56:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.7:x=90:y=h*0.735:alpha='min(max((t-0.4)/0.3,0),1)*min(max((3.4-t)/0.3,0),1)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='ang kasambahay':fontsize=42:fontcolor=white:borderw=3:bordercolor=black@0.7:x=92:y=h*0.735+86:alpha='min(max((t-0.4)/0.3,0),1)*min(max((3.4-t)/0.3,0),1)'")
clip('s04','ep2-04-take1',0.3,3.3,WARM)
clip('s05','ep2-05-take1',0.4,5.0,WARM)
clip('s06','ep2-06-take1',0.0,4.6,WARM)
# freeze on the lonely bride, then glitch into the REWIND card
hold('s06freeze','ep2-06-take1',4.55,0.7,WARM,"hue=s='1-0.7*min(t/0.4,1)',eq=brightness='-0.1*min(t/0.5,1)':eval=frame")
out=f'v/{len(segs):02d}_rewind.mp4'
run(['ffmpeg','-y','-i',f'{R}/ep2-06-take1.mp4','-i',f'{R}/ep2-05-take1.mp4','-i',f'{R}/ep2-04-take1.mp4','-filter_complex',
 f"[2:v]trim=0:5,setpts=PTS-STARTPTS[c];[1:v]trim=0:5,setpts=PTS-STARTPTS[b];[0:v]trim=0:4.6,setpts=PTS-STARTPTS[a];[c][b][a]concat=n=3:v=1,reverse,setpts=PTS/10,{WARM},hue=s=0.4,rgbashift=rh=-8:bh=8,noise=alls=25:allf=t,{FIN}"]+enc(out)); segs.append(('rewind',out))
hold('title','ep2-07-take1',0.5,1.3,COOL,
     "eq=brightness=-0.25,drawbox=x=0:y=ih*0.40:w=iw:h=250:color=black@0.55:t=fill,"
     f"drawtext=fontfile={FONT}:text='◀◀ REWIND':fontsize=128:fontcolor=0xFF4B4B:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.40+28,"
     f"drawtext=fontfile={FONT}:text='ANG HINDI NIYO NAKITA':fontsize=54:fontcolor=white:x=(w-tw)/2:y=h*0.40+172")
# ---- REWIND: each trick was a rescue ----
GLITCH="rgbashift=rh=-6:bh=6,noise=alls=18:allf=t"
clip('keyflash','ep2-04-take1',2.75,3.3,COOL,extra=GLITCH,zoom=0.10)
clip('s07a','ep2-07-take1',0.0,2.2,COOL,extra="crop=430:764:290:250,scale=1080:1920:flags=lanczos,drawbox=x=0:y=ih*0.12:w=iw:h=120:color=black@0.5:t=fill:enable='lt(t,2.4)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='ANG KOTSE NI LIZA':fontsize=46:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.12+30:enable='lt(t,2.4)'")
clip('s07b','ep2-07-take1',3.0,6.0,COOL,extra='crop=432:768:250:40',zoom=0.05)
clip('potflash','ep2-05-take1',2.6,3.2,COOL,extra=GLITCH,zoom=0.10)
clip('s08','ep2-08-take1',0.0,6.0,COOL,extra="drawbox=x=60:y=ih*0.735:w=8:h=150:color=0xE8C46A@0.9:t=fill:enable='between(t,2.8,5.6)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='MIGUEL':fontsize=56:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.7:x=90:y=h*0.735:alpha='min(max((t-2.8)/0.3,0),1)*min(max((5.6-t)/0.3,0),1)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='anak ni Celia, asawa ni Liza':fontsize=42:fontcolor=white:borderw=3:bordercolor=black@0.7:x=92:y=h*0.735+86:alpha='min(max((t-2.8)/0.3,0),1)*min(max((5.6-t)/0.3,0),1)',drawbox=x=0:y=ih*0.12:w=iw:h=120:color=black@0.5:t=fill:enable='lt(t,2.6)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='ANG ULAM PARA KAY LIZA':fontsize=46:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.12+30:enable='lt(t,2.6)'")
hold('s08hold','ep2-08-take1',5.95,1.3,COOL,"eq=brightness='-0.08*min(t/0.6,1)':eval=frame")
white(0.083)
# ---- Part 2: the trap (present, into the night) ----
clip('s09','ep2-09-take1',1.0,6.0,WARM,extra="drawbox=x=60:y=ih*0.735:w=8:h=150:color=0xE8C46A@0.9:t=fill:enable='between(t,0.3,2.8)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='LIZA':fontsize=56:fontcolor=0xE8C46A:borderw=3:bordercolor=black@0.7:x=90:y=h*0.735:alpha='min(max((t-0.3)/0.3,0),1)*min(max((2.8-t)/0.3,0),1)',drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='ang bagong asawa ni Miguel':fontsize=42:fontcolor=white:borderw=3:bordercolor=black@0.7:x=92:y=h*0.735+86:alpha='min(max((t-0.3)/0.3,0),1)*min(max((2.8-t)/0.3,0),1)'",zoom=0.06)
clip('s10','ep2-10-take1',0.8,6.0,NIGHT)
clip('s11','ep2-11-take1',0.0,5.0,NIGHT)
clip('s12','ep2-12-take2',0.6,6.4,NIGHT,zoom=0.06)
clip('s13','ep2-13-take1',0.0,7.0,NIGHT)
clip('s14','ep2-14-take1',0.0,5.6,NIGHT,zoom=0.08)
last=segs[-1][1]
sp.run(['ffmpeg','-y','-sseof','-0.06','-i',last,'-frames:v','1','v/lastframe.png'],check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
out=f'v/{len(segs):02d}_end.mp4'; d=2.4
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
