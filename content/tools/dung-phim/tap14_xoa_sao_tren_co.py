# xóa hình vàng/cam trên cờ ở clip 4: đổi thành màu nền cờ (đỏ sẫm)
import numpy as np, subprocess as sp
W,H=720,1280
r=sp.Popen(['ffmpeg','-v','error','-i','m4.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
w=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','m4c.mp4'],stdin=sp.PIPE)
i=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]
    mx=a.max(2); s=(mx-a.min(2))/np.maximum(mx,1)
    m=np.clip((s-.55)/.12,0,1)*np.clip((R-95)/35,0,1)*np.clip((G/np.maximum(R,1)-.27)/.1,0,1)
    if 60<=i<84:
        m2=np.clip((R-B-45)/30,0,1)*np.clip((G/np.maximum(R,1)-.25)/.1,0,1)*np.clip((R-80)/30,0,1); m2[270:]=0; m=np.maximum(m,m2)
    m[int(H*(.45 if i<83 else .85)):]=0
    p=np.pad(m,1); m=np.maximum.reduce([p[1:-1,1:-1],p[:-2,1:-1]*.9,p[2:,1:-1]*.9,p[1:-1,:-2]*.9,p[1:-1,2:]*.9])[...,None]
    y=(.3*R+.59*G+.11*B)[...,None]; tgt=np.concatenate([y*.45+45,y*.12+16,y*.12+18],2)
    w.stdin.write(np.clip(a*(1-m)+tgt*m,0,255).astype(np.uint8).tobytes()); i+=1
w.stdin.close(); w.wait(); print(i)
