import sys,numpy as np,scipy.io.wavfile as w,scipy.signal as sg
def an(p):
    sr,x=w.read(p);x=x/32768.;x=x if x.ndim==1 else x[:,0];n=int(.04*sr);h=int(.01*sr);y=sg.sosfilt(sg.butter(4,900,fs=sr,output='sos'),x);f0=[];e=[]
    for i in range(0,len(x)-n,h):
        s=y[i:i+n]*np.hanning(n);E=np.sqrt((x[i:i+n]**2).mean());e.append(E)
        if E<.015:f0.append(0);continue
        a=np.fft.irfft(np.abs(np.fft.rfft(s,4*n))**2)[:n];lo,hi=int(sr/300),int(sr/60);k=lo+a[lo:hi].argmax();f0.append(sr/k if a[k]>.5*a[0] else 0)
    f=np.array(f0);e=np.array(e);v=f[f>0];st=12*np.log2(v/np.median(v));S=np.abs(np.fft.rfft(x))**2;q=np.fft.rfftfreq(len(x),1/sr);S=S[q>80];q=q[q>80]
    print(f"{p:26s} sr={sr} dur={len(x)/sr:.1f} F0med={np.median(v):.0f}Hz variacao={np.std(st):.2f}st p10-p90={np.percentile(v,10):.0f}-{np.percentile(v,90):.0f} falando={np.mean(e>.015):.2f} brilho={(S*q).sum()/S.sum():.0f}Hz agudos={S[q>3000].sum()/S.sum():.4f}")
for p in sys.argv[1:]:an(p)
