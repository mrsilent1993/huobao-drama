"""Dải trống 60 giây cho trailer mẫu 5, tạo bằng mã. Chạy trong content/: python3 tools/trong_60s.py"""
import subprocess, numpy as np
SR=48000; N=60*SR; R=np.random.default_rng(1418); y=np.zeros(N+4*SR)
def danh(t,v,f=52,dai=2.2):
    f*=1.45
    n=int(dai*SR); x=np.arange(n)/SR; pha=2*np.pi*np.cumsum(f*(1+.9*np.exp(-x*28)))/SR
    s=np.sin(pha)*np.exp(-x*2.6)+.7*np.sin(pha*2.14)*np.exp(-x*4)+.5*np.sin(pha*3.3)*np.exp(-x*7)+.3*np.sin(pha*4.6)*np.exp(-x*10)  # họa âm giữa để loa điện thoại phát được
    k=np.convolve(R.standard_normal(n),np.ones(24)/24,'same')*np.exp(-x*60)*1.6
    i=int(t*SR); y[i:i+n]+=v*(s+k)*np.minimum(1,x*900)
for t in (2,8.5): danh(t,1,46,3.6)
for t in (10.1,13.3,16.6): danh(t,1,48,3)
danh(30.8,1,46,3); danh(33,.8,48,2.6)                 # clip 3 lặng, clip 4 bắt đầu
t,nhip=35.,.9
while t<40: danh(t,.55+.35*(t-35)/5,54); t+=nhip; nhip=max(.36,nhip*.88)
t=40.; k=0
while t<49.7: danh(t,(1 if k%4==0 else .62 if k%2==0 else .42),50 if k%4==0 else 66,1.1 if k%4 else 1.8); t+=60/150/2; k+=1
cat=int(49.8*SR); m=int(.05*SR); y[cat:cat+m]*=np.linspace(1,0,m); y[cat+m:]=0
danh(50.1,2.4,44,4)
h=np.zeros(int(2.4*SR)); x=np.arange(len(h))/SR; h=R.standard_normal(len(h))*np.exp(-x*2.6); h=np.convolve(h,np.ones(40)/40,'same'); h/=np.sqrt((h**2).sum())
def vang(a,g): 
    L=len(a)+len(h); return np.fft.irfft(np.fft.rfft(a,L)*np.fft.rfft(h,L),L)[:len(a)]*g
uot=vang(y,.28); lang=np.ones(len(y)); i=int(49.8*SR); lang[i:int(50.1*SR)]=.25; z=(y+uot*lang)[:N]
z=np.tanh(z/np.abs(z).max()*2.2); z*=.89/np.abs(z).max(); z[-SR:]*=np.linspace(1,0,SR)
ra='lam-son/giong/trailer-60s-tieng-trong/trong-60s.mp3'
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','-b:a','192k',ra],input=z.astype(np.float32).tobytes(),check=True)
print(ra,[float(round(20*np.log10(np.sqrt((z[i*SR*10:(i+1)*SR*10]**2).mean())+1e-9),1)) for i in range(6)])
