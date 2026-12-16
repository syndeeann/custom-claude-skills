import subprocess as sp, json, numpy as np, scipy.io.wavfile as wf, os
R='/mnt/user-data/uploads/Downloads/KONTRABIDA/ep1-raw'; SEP='/home/claude/sep/htdemucs'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H,FPS=1080,1920,24
WARM="eq=brightness=-0.035:contrast=1.06:saturation=1.04,colorbalance=rs=0.05:bs=-0.05:rm=0.03:bm=-0.04"
COOL="eq=brightness=-0.03:contrast=1.05:saturation=0.70,colorbalance=rs=-0.03:bs=0.06:rm=-0.02:bm=0.05"
NIGHT="eq=contrast=1.05:saturation=0.98"
FIN=f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.35,noise=alls=3:allf=t,format=yuv420p,fps={FPS}"
def run(c): sp.run(c,check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
def enc(out): return ['-an','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r',str(FPS),out]
def dur(f): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]
def clip(name,src,a,b,grade,extra='',zoom=0):
    out=f'v/{len(segs):02d}_{name}.mp4'
    zp=f",zoompan=z='1+{zoom}*on/{int((b-a)*FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}" if zoom else ''
    lut=f"lut3d=file=luts/{src}.cube," if os.path.exists(f'luts/{src}.cube') else ''
    vf=f"trim={a}:{b},setpts=PTS-STARTPTS,{lut}{grade}{','+extra if extra else ''},{FIN}{zp}"
    run(['ffmpeg','-y','-i',f'{R}/{src}.mp4','-vf',vf]+enc(out)); segs.append((name,out))
def still(name,src,t,d,grade,text=None,sub=None,dark=0.0):
    out=f'v/{len(segs):02d}_{name}.mp4'
    vf=f"trim=start={t},setpts=PTS-STARTPTS,select=eq(n\\,0),{grade},eq=brightness={-dark},{FIN.replace(',fps=24','')},loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB"
    if text: vf+=f",drawtext=fontfile={FONT}:text='{text}':fontsize=96:fontcolor=white:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.42"
    if sub: vf+=f",drawtext=fontfile={FONT}:text='{sub}':fontsize=46:fontcolor=white@0.9:x=(w-tw)/2:y=h*0.42+130"
    run(['ffmpeg','-y','-i',f'{R}/{src}.mp4','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append((name,out))
def white(d):
    out=f'v/{len(segs):02d}_flash.mp4'
    run(['ffmpeg','-y','-f','lavfi','-i',f'color=white:s={W}x{H}:r={FPS}:d={d}']+enc(out)); segs.append(('flash',out))
# --- picture (v4: real slap, tighter pacing, shattered-glass ending) ---
clip('s01a','ep1-01-take1',0.4,1.0,WARM)
white(0.083)
clip('s01b','ep1-01-take1',3.4,4.5,WARM)
clip('s02','ep1-02-take3',1.0,2.9,WARM,extra='setpts=PTS/0.8,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1')
clip('s03','ep1-03-take1',0.0,4.0,WARM,zoom=0.10)
clip('s04','ep1-04-take1',2.95,4.0,WARM,extra='setpts=PTS/0.55,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1')
clip('s05','ep1-05-take1',0.0,3.2,WARM,zoom=0.08)
clip('s06','ep1-06-take1',0.8,4.4,WARM)
clip('s07','ep1-07-take1',0.0,2.5,WARM)
out=f'v/{len(segs):02d}_s07freeze.mp4'
d=1.6
vf=(f"trim=start=2.45,setpts=PTS-STARTPTS,select=eq(n\\,0),lut3d=file=luts/ep1-07-take1.cube,{WARM},hue=s=0.3,{FIN.replace(',fps=24','')},loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB,"
    f"eq=brightness='-0.18*min(t/0.3,1)':eval=frame,"
    f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='KONTRABIDA':fontsize='if(lt(t,0.5),150-36*t/0.5,114)':fontcolor=0xE8C46A:borderw=6:bordercolor=black@0.7:x=(w-tw)/2:y=h*0.40:alpha='min(max((t-0.3)/0.12,0),1)',"
    f"drawtext=fontfile={FONT}:text='Bawat Sampal, May Dahilan':fontsize=50:fontcolor=white:borderw=3:bordercolor=black@0.7:x=(w-tw)/2:y=h*0.40+140:alpha='min(max((t-0.7)/0.3,0),1)',format=yuv420p")
run(['ffmpeg','-y','-i',f'{R}/ep1-07-take1.mp4','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append(('s07freeze',out))
out=f'v/{len(segs):02d}_rewind.mp4'
run(['ffmpeg','-y','-i',f'{R}/ep1-07-take1.mp4','-i',f'{R}/ep1-06-take1.mp4','-filter_complex',
 f"[1:v]trim=0:5,setpts=PTS-STARTPTS[b];[0:v]trim=0:3,setpts=PTS-STARTPTS[a];[b][a]concat=n=2:v=1,reverse,setpts=PTS/6,{WARM},hue=s=0.4,rgbashift=rh=-8:bh=8,noise=alls=25:allf=t,{FIN}"]+enc(out)); segs.append(('rewind',out))
out=f'v/{len(segs):02d}_title.mp4'
d=1.2
vf=(f"trim=start=0.3,setpts=PTS-STARTPTS,select=eq(n\\,0),lut3d=file=luts/ep1-08-take1.cube,{COOL},{FIN.replace(',fps=24','')},loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB,eq=brightness=-0.22,"
    f"drawbox=x=0:y=ih*0.40:w=iw:h=250:color=black@0.55:t=fill,"
    f"drawtext=fontfile={FONT}:text='◀◀ REWIND':fontsize=128:fontcolor=0xFF4B4B:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.40+28,"
    f"drawtext=fontfile={FONT}:text='2 MINUTO BAGO ANG SAMPAL':fontsize=54:fontcolor=white:x=(w-tw)/2:y=h*0.40+172,format=yuv420p")
run(['ffmpeg','-y','-i',f'{R}/ep1-08-take1.mp4','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append(('title',out))
clip('s08','ep1-08-take1',0.3,5.6,COOL)
clip('s09','ep1-09-take1',1.9,4.3,COOL)
clip('s10','ep1-10-take1',0.0,5.4,COOL)
out=f'v/{len(segs):02d}_s11.mp4'
parts=[(0.0,0.5,0.4),(2.0,2.75,0.4),(4.25,5.25,0.4),(6.3,6.95,1.0)]
fc=''
for i,(a,b,sp_) in enumerate(parts):
    sl=f",minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if sp_<1 else ''
    fc+=f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp_}{sl},lut3d=file=luts/ep1-11-take1.cube,{COOL},{FIN},settb=1/24[p{i}];"
L=[(b-a)/sp_ for a,b,sp_ in parts]; xd=0.25; off=0; prev='p0'
for i in range(1,len(parts)):
    off+=L[i-1]-xd; fc+=f"[{prev}][p{i}]xfade=transition=fade:duration={xd}:offset={off:.3f}[x{i}];"; prev=f'x{i}'
run(['ffmpeg','-y','-i',f'{R}/ep1-11-take1.mp4','-filter_complex',fc.rstrip(';'),'-map',f'[{prev}]']+enc(out)); segs.append(('s11',out))
clip('s12','ep1-12-take2',0.5,4.7,COOL)
clip('s13','ep1-13-take2',0.4,5.4,COOL,zoom=0.06)
clip('s14','ep1-14-take1',0.4,7.0,WARM)
out=f'v/{len(segs):02d}_s15photo.mp4'
run(['ffmpeg','-y','-loop','1','-i','f15.png','-vf',f"crop=290:516:70:250,scale={W}:{H}:flags=lanczos,format=gbrp,eq=saturation=0.65:brightness=-0.02,colorbalance=rs=0.06:gs=0.02:bs=-0.06,split[a][b];[b]gblur=sigma=18[bb];[a][bb]blend=all_mode=screen:all_opacity=0.22,vignette=PI/4,zoompan=z='1+0.12*on/{int(1.6*FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},noise=alls=3:allf=t,format=yuv420p",'-frames:v',str(int(1.6*FPS))]+enc(out)); segs.append(('s15photo',out))
clip('s15','ep1-15-take1',2.25,7.0,NIGHT)
clip('s16','ep1-16-take1',0.0,5.0,NIGHT,zoom=0.14)
# ending: freeze on Celia's face after the vow, then the card
last=segs[-1][1]
sp.run(['ffmpeg','-y','-sseof','-0.06','-i',last,'-frames:v','1','v/lastframe.png'],check=True,stdout=sp.DEVNULL,stderr=sp.DEVNULL)
out=f'v/{len(segs):02d}_end.mp4'
d=2.2
vf=(f"loop=loop={int(d*FPS)}:size=1:start=0,setpts=N/{FPS}/TB,hue=s='1-0.6*min(t/0.6,1)',"
    f"eq=brightness='-0.12*min(t/0.8,1)':eval=frame,vignette=PI/3.5,"
    f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='KONTRABIDA':fontsize=92:fontcolor=0xE8C46A:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.70:alpha='min(max((t-0.5)/0.4,0),1)',drawtext=fontfile={FONT}:text='Itutuloy...':fontsize=70:fontcolor=white:borderw=4:bordercolor=black@0.6:x=(w-tw)/2:y=h*0.70+120:alpha='min(max((t-0.9)/0.4,0),1)',format=yuv420p")
run(['ffmpeg','-y','-i','v/lastframe.png','-vf',vf,'-frames:v',str(int(d*FPS))]+enc(out)); segs.append(('end',out))
with open('v/list.txt','w') as f:
    for _,o in segs: f.write(f"file '{os.path.abspath(o)}'\n")
starts={}; t=0
for n,o in segs: d=dur(o); starts[n]=(t,d); t+=d
json.dump(starts,open('timeline.json','w'),indent=1); print('picture',round(t,2),'s')
