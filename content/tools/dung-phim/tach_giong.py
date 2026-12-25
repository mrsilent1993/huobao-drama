import torch, soundfile as sf
from demucs.pretrained import get_model
from demucs.apply import apply_model
torch.set_num_threads(4)
m=get_model('htdemucs'); m.eval()
for k in (2,3,4):
    x,sr=sf.read(f'w{k}.wav',dtype='float32'); x=torch.from_numpy(x.T.copy()); r=x.mean(0); mu,sd=r.mean(),r.std()
    with torch.no_grad(): o=apply_model(m,((x-mu)/sd)[None],shifts=1,overlap=.25)[0]*sd+mu
    v=o[m.sources.index('vocals')]; sf.write(f'v{k}.wav',v.T.numpy(),sr); sf.write(f'n{k}.wav',(x-v).T.numpy(),sr)
