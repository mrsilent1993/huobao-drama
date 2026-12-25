import numpy as np, soundfile as sf, subprocess as sp
sr=44100; rd=lambda f:sf.read(f,always_2d=True)[0]
du=lambda f:float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
D=[du(f't{i}.mp4') for i in range(1,6)]; S=np.concatenate([[0],np.cumsum(D)]); T=du('hinh.mp4'); N=int(T*sr); print(S,T)
nen=np.zeros((N,2)); hu=np.zeros((N,2)); vo=np.zeros((N,1))
def rms(x): return np.sqrt((x**2).mean())
def dat(b,x,t,db=None,fi=.02,fo=.05):
    x=x.copy(); 
    if x.shape[1]==1 and b.shape[1]==2: x=np.repeat(x,2,1)
    if db is not None: x*=10**(db/20)/rms(x)
    a,c=int(fi*sr),int(fo*sr); x[:a]*=np.linspace(0,1,a)[:,None]; x[-c:]*=np.linspace(1,0,c)[:,None]
    i=int(t*sr); n=min(len(x),N-i); b[i:i+n]+=x[:n]
def cat(x,a,b): return x[int(a*sr):int(b*sr)]
def lap(x,L,cf=.6):                       # nối vòng, mỗi vòng đổi nhẹ tốc độ để không nghe lặp
    out=np.zeros((int(L*sr)+len(x)*2,2)); p=0; k=0; c=int(cf*sr)
    while p<L*sr:
        s=[1,.95,1.04,.92][k%4]; idx=np.arange(0,len(x)-1,s); y=np.stack([np.interp(idx,np.arange(len(x)),x[:,j]) for j in(0,1)],1)
        if k%2: y=y[:,::-1].copy()
        w=np.ones(len(y)); w[:c]=np.sqrt(np.linspace(0,1,c)); w[-c:]=np.sqrt(np.linspace(1,0,c)); out[p:p+len(y)]+=y*w[:,None]; p+=len(y)-c; k+=1
    return out[:int(L*sr)]
w2,w3,w4,w5=[rd(f'w{k}.wav') for k in(2,3,4,5)]; n2=rd('n2.wav'); m=rd('mua44.wav')
# mưa suốt tập
dat(nen,m[:int(9.9*sr)],0,-31,.15,.1)
dat(nen,lap(cat(m,4.3,9.8),T-S[1]),S[1]-.05,-33,.1,.6)
# pháo: nổ ngay cuối cảnh 1, vọng sang cảnh 2
dat(hu,cat(w2,0,2.2),S[1]-.45,-13,.005,1.4)
dat(nen,cat(n2,2,9.9),S[1],-25,.3,.3)
tran=cat(w3,6.15,9.85)
b=lap(tran,D[2]+D[3]+.3); L=len(b); e=np.interp(np.arange(L)/sr,[0,1.3,2.6,D[2]+4.6,D[2]+5.6],[0,.12,1,1,.5])[:,None]
dat(nen,b*e/rms(b)*10**(-19/20),S[2],None,.01,.3)
dat(nen,cat(w4,5.3,9.8),S[3]+5.3,-21,.8,.25)
dat(nen,cat(n2,2,8.5),S[4],-30,.3,1)        # chân lội bùn khi giặc tháo chạy
dat(nen,cat(w5,5.7,9.9),S[4]+5.9,-24,.6,1.2)
# cổng đóng sầm
t=np.arange(int(.9*sr))/sr; r=np.random.default_rng(5); z=np.cumsum(r.standard_normal(len(t))); z-=np.convolve(z,np.ones(900)/900,'same'); z/=abs(z).max()
sam=(np.sin(2*np.pi*(62*t-14*t*t))*np.exp(-t*7)+.8*z*np.exp(-t*16)+.35*np.sin(2*np.pi*31*t)*np.exp(-t*4))[:,None]
dat(hu,sam,S[4]+5.42+1.08,-17,.002,.2)
g={k:rd(f'g{k}.wav') for k in('1','2-moi','3','4','5')}
V=lambda x,t:dat(vo,x,t,None,.01,.03)
V(g['1'],.5)
q=g['2-moi']; V(cat(q,0,1.5),S[1]+.35); V(cat(q,1.9,5.0),S[1]+1.85); V(cat(q,5.55,8.3),S[1]+5.05)
V(g['3'],S[2]+.7); V(g['4'],S[3]+.8); V(g['5'],S[4]+.5)
# hạ nền khi có lời
k=int(.05*sr); env=np.convolve(np.abs(vo[:,0]),np.ones(k)/k,'same'); on=(env>.012).astype(float); h=int(.35*sr); on=np.convolve(on,np.ones(h)/h,'same')
nen*=(1-.62*np.clip(on*1.6,0,1))[:,None]
x=nen+hu+np.repeat(vo,2,1)*1.0; x[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))[:,None]
sf.write('tieng.wav',x/max(1,abs(x).max()/.98),sr)
