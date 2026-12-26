import cv2, numpy as np, subprocess as sp, json
R='/home/claude/kb3/raw'
# clip -> (group, trim in, trim out)
C={'ep3-01-take1':('rain',1.45,4),'ep3-02-take2':('rain',0.5,3.6),'ep3-03-take1':('rain',1.8,5),'ep3-04-take1':('rain',1.6,5.6),
   'ep3-11-take1':('rain',1.35,5.2),'ep3-12-take1':('rain',0,6),'ep3-08-take2':('rain',0,5.6),
   'ep3-06-take2':('foyer',0,6),
   'ep3-14-take2':('hotel',1.6,6),'ep3-15-take1':('hotel',0.8,6),'ep3-16-take1':('hotel',0,4)}
def frames(c,a,b,n=8):
    out=[]
    for t in np.linspace(a+0.1,b-0.1,n):
        raw=sp.check_output(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f'{R}/{c}.mp4','-frames:v','1','-vf','scale=180:320','-f','rawvideo','-pix_fmt','rgb24','-'])
        out.append(np.frombuffer(raw,np.uint8).reshape(320,180,3))
    return np.concatenate(out)
def stats(img):
    lab=cv2.cvtColor(img.astype(np.float32)/255,cv2.COLOR_RGB2LAB).reshape(-1,3)
    return lab.mean(0),lab.std(0)
S={c:stats(frames(c,a,b)) for c,(g,a,b) in C.items()}
ref={}
for g in set(v[0] for v in C.values()):
    ms=[S[c] for c in C if C[c][0]==g]
    # reference = median of the group, so one odd clip does not pull the look
    ref[g]=(np.median([m for m,s in ms],0),np.median([s for m,s in ms],0))
N=33; grid=np.stack(np.meshgrid(*[np.linspace(0,1,N)]*3,indexing='ij'),-1)  # r,g,b
rgb=grid.reshape(-1,3).astype(np.float32)
lab=cv2.cvtColor(rgb.reshape(-1,1,3),cv2.COLOR_RGB2LAB).reshape(-1,3)
for c,(g,a,b) in C.items():
    (ms,ss),(mt,st)=S[c],ref[g]
    k=np.clip(st/np.maximum(ss,1e-3),0.85,1.18)
    mt=ms+np.clip(mt-ms,[-7,-3,-4],[7,3,4])      # cap brightness/tint moves
    new=(lab-ms)*k+mt
    out=lab+0.7*(new-lab)
    o=cv2.cvtColor(out.reshape(-1,1,3).astype(np.float32),cv2.COLOR_LAB2RGB).reshape(N,N,N,3).clip(0,1)
    with open(f'luts/{c}.cube','w') as f:
        f.write(f'LUT_3D_SIZE {N}\n')
        for bi in range(N):
            for gi in range(N):
                for ri in range(N): f.write('%.5f %.5f %.5f\n'%tuple(o[ri,gi,bi]))
    print(c,g,'L %.0f->%.0f a %.1f->%.1f b %.1f->%.1f'%(ms[0],mt[0],ms[1],mt[1],ms[2],mt[2]))
