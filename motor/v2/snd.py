import numpy as np, scipy.io.wavfile as wf, scipy.signal as sg
sr=44100;T=70.4;N=int(T*sr);rng=np.random.default_rng(1)
M=np.zeros((N,2));X=np.zeros((N,2))
def add(B,t,s,g=1,pan=0.):
    i=int(t*sr)
    if s.ndim==1:s=np.stack([s*np.sqrt((1-pan)/2),s*np.sqrt((1+pan)/2)],1)*1.414
    if i<0:s=s[-i:];i=0
    n=min(len(s),N-i)
    if n>0:B[i:i+n]+=s[:n]*g
tt=lambda d:np.arange(int(d*sr))/sr
nt=lambda m:440*2**((m-69)/12)
def lp(x,f,o=2,b='low'):return sg.sosfilt(sg.butter(o,f,b,fs=sr,output='sos'),x,axis=0)
def whoosh(d,up=True,lo=200,hi=4500,peak=.75):
    t=tt(d);n=rng.normal(size=(len(t),2));k=t/d;env=np.where(k<peak,(k/peak)**2.5,((1-k)/(1-peak))**1.6)
    a=lp(n,[lo,lo*4],2,'band');b=lp(n,[lo*4,hi],2,'band');m=(k if up else 1-k)[:,None]
    return (a*(1-m)+b*m)*env[:,None]*.5
def boom(d=1.8,f0=95,f1=34):
    t=tt(d);f=f1+(f0-f1)*np.exp(-t*9);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*2.6)*np.minimum(t/.004,1)+lp(rng.normal(size=len(t)),900)*np.exp(-t*22)*.5
def bell(m,d=1.6,b=2.76):
    t=tt(d);f=nt(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*b*t)*np.exp(-t*6)+.2*np.sin(4*np.pi*f*t))*np.exp(-t*3.6)*np.minimum(t/.003,1)
def tick(f=2600):t=tt(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*120)
# music: (start,end,bass,chord,arpeggio level)
SEC=[(0,6.9,33,[57,60,64,71],.8),(6.9,12.4,29,[57,60,65,67],.45),(12.4,16.5,26,[57,62,65,69],.6),(16.5,20.6,28,[59,64,67,71],1.),(20.6,24.6,33,[57,60,64,72],.4),
(30.4,35.1,29,[57,60,65,72],.8),(35.1,39.1,31,[59,62,67,74],1.),(39.1,43.4,33,[57,60,64,71],.9),(43.4,50.9,29,[60,64,65,72],.6),(50.9,54.4,31,[59,62,67,74],.9),(54.4,58.3,33,[60,64,69,76],1.),(58.3,62.4,29,[57,60,65,72],.5),(62.4,66.9,31,[59,62,67,74],1.),(66.9,70.4,33,[57,60,64,71],.7)]
bt=60/104/2
for a,b,ba,ch,ar in SEC:
    d=b-a+1.2;t=tt(d);env=np.minimum(t/.9,1)*np.minimum((d-t)/1.2,1);p=np.zeros((len(t),2))
    for m in ch:
        for c in(0,1):
            for dt in(-.06,.05):
                f=nt(m-12)*2**((dt+(c-.5)*.05)/12);ph0=rng.random()*6.28
                for h in range(1,7):p[:,c]+=np.sin(2*np.pi*f*h*t+ph0*h)/h**1.6*(.7+.3*np.sin(2*np.pi*.11*t+h+c))
    add(M,a-.25,lp(p,1500)*env[:,None]*.030)
    f=nt(ba);add(M,a-.05,(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*env*.11)
    seq=ch+[ch[1]+12,ch[2]+12,ch[3],ch[2]];k=0;q=np.ceil(a/bt)*bt
    while q<b-.05:
        add(M,q,bell(seq[(k*3)%8]+12,.9,2.0),.040*ar*(1 if k%4==0 else .65),.6*np.sin(k*1.7));
        if k%4==0 and ar>=.6:
            u=tt(.28);add(M,q,np.sin(2*np.pi*np.cumsum(46+70*np.exp(-u*30))/sr)*np.exp(-u*11),.20*ar)
        k+=1;q+=bt
dl=int(.4327*sr);D=M.copy()
for r in(.28,.12):D=np.roll(D,dl,0)[:,::-1];D[:dl]=0;M+=lp(D,2500)*r
# sfx
add(X,0,boom(),.55)
add(X,5.55,whoosh(1.7,True,peak=.82),.55);add(X,6.95,boom(),.6)
for i in range(16):add(X,7.2+3.4*(i/16)**.8,tick(1500+i*90),.05,.3)
z=tt(1.8);add(X,10.5,lp(rng.normal(size=(len(z),2)),[1200,5000],2,'band')*(np.minimum(z/.3,1)*np.minimum((1.8-z)/.5,1)*(.6+.4*np.sin(2*np.pi*9*z)))[:,None],.05)
add(X,12.35,whoosh(1.3,False,120,2500,.5),.4);add(X,13.45,boom(1.5,70,30),.4)
add(X,15.6,whoosh(1.9,True,150,5000,.6),.5)
import importlib
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
g=np.arange(16,20,.001);e=15+.6*ss(16.3,17.5,g)+6.4*ss(17.2,19.35,g)
for k in range(16,23):
    t0=g[np.argmax(e>=k-.02)];add(X,t0-.22,whoosh(.45,True,400,7000,.5),.28,);add(X,t0,bell(57+[0,3,5,7,10,12,15][k-16],.8),.13);add(X,t0,boom(.5,120,55),.22)
add(X,19.33,boom(2.2),.6);add(X,20.4,whoosh(.9,False,150,2500,.4),.25)
add(X,21.65,bell(76,1.5),.12)
v=whoosh(1.3,True,200,7000,.93);add(X,23.55,v,.5);add(X,24.8,bell(93,3.0,3.0),.12);add(X,24.8,boom(1.2,60,30),.35)
z=tt(2.3);add(X,27.0,lp(rng.normal(size=(len(z),2)),[90,420],2,'band')*(np.sin(np.pi*z/2.3)*(.5+.5*np.sin(2*np.pi*.9*z)))[:,None],.30)
u=tt(1.6);add(X,27.8,(np.sin(2*np.pi*np.cumsum(110+330*(u/1.6)**2)/sr)*(u/1.6)**2.5),.10);add(X,27.75,whoosh(1.7,True,200,8000,.97),.45)
add(X,29.4,boom(2.4,110,30),.95);add(X,29.4,whoosh(1.6,False,150,7000,.04),.5)
z=tt(4.4);hum=(np.sin(2*np.pi*120*z)+.5*np.sin(2*np.pi*240*z)+.3*np.sin(2*np.pi*360*z))*(1+.3*np.sin(2*np.pi*50*z));add(X,30.9,hum*np.minimum(z/.1,1)*np.minimum((4.4-z)/.4,1),.022)
z=tt(.35);add(X,30.9,lp(rng.normal(size=len(z)),[1500,8000],2,'band')*np.exp(-z*14),.22);add(X,30.62,boom(1.2),.4);add(X,32.2,tick(900),.2)
add(X,34.75,whoosh(.8,True),.3);add(X,36.92,bell(81,1.4),.17);add(X,36.92,boom(.8,90,45),.35);add(X,38.02,bell(76,1.4),.17);add(X,38.02,boom(.8,80,40),.35);add(X,38.5,whoosh(.9,True),.35)
for i in range(17):
    s=39.15+(0 if i<2 else (i-1)*.16);z=tt(.4);add(X,s,lp(rng.normal(size=len(z)),[2500,9000],2,'band')*np.exp(-z*9),.09,rng.uniform(-.8,.8));add(X,s,bell(rng.choice([81,84,88,91]),.5),.035,rng.uniform(-.8,.8))
add(X,42.9,whoosh(1.4,False,90,1500,.45),.4);add(X,45.75,boom(1.8,85,38),.5);add(X,45.75,bell(72,2),.10)
for i,s in enumerate([51.98,52.25,52.5,52.75,53.0,53.25,53.5,53.8,54.0]):add(X,s,bell([67,69,71,74,76,79,81,83,86][i],1.3),.11,(-1)**i*.5);add(X,s,boom(.5,110,55),.18)
add(X,57.7,whoosh(1.5,True,150,4000,.7),.35);add(X,60.45,boom(2.2),.65);add(X,60.45,bell(81,2),.10)
add(X,61.9,whoosh(.8,True,300,8000,.8),.4)
z=tt(3.6);d=np.zeros((len(z),2));
for i in range(150):add_t=rng.random()*3.4;j=int(add_t*sr);b=tick(rng.uniform(2500,6500));p=rng.random();d[j:j+len(b),0]+=b*p;d[j:j+len(b),1]+=b*(1-p)
add(X,62.6,d*np.minimum((3.6-z)/1.2,1)[:,None],.035);add(X,62.9,whoosh(3.9,False,120,3000,.6),.28);add(X,66.7,boom(1.6),.45)
add(X,69.3,whoosh(1.15,True,200,5000,.95),.35)
# voice
r0,v=wf.read('../narr/speko.wav');v=v/32768.;V=np.zeros(N+sr*2)
S=[0,6.7,12.4,26.7,43.3,50.7,58.2];C=[0,5.45,9.9,22.95,38.35,44.5,50.8,61.52]
m=np.ones(len(v));i0,i1=int(17.93*r0),int(18.17*r0);f=int(.015*r0);m[i0:i1]=0;m[i1:i1+f]=np.linspace(0,1,f);v*=m
for i in range(7):
    s=v[int(C[i]*r0):int(C[i+1]*r0)].copy();n=int(.02*r0);s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);s=sg.resample_poly(s,147,80);j=int((S[i]+.3)*sr);V[j:j+len(s)]+=s
V=lp(V[:N],75,2,'high');wf.write('voice.wav',sr,(V*30000).astype(np.int16))
# duck under voice; near-silence on "ponto"
en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.50*np.clip(en/.05,0,1)
g=np.arange(N)/sr;hole=1-np.interp(g,[24.2,24.9,26.9,28.5],[0,1,1,0])*.93
vr=V[np.abs(V)>.01].std();B=M*(duck*hole)[:,None]*.62+X*(1-.35*(1-duck)/.5)[:,None]*.60
Y=V[:,None]*(.17/vr)+B*.78;Y=np.tanh(Y*1.05)
Y[-int(.25*sr):]*=np.linspace(1,.25,int(.25*sr))[:,None]
wf.write('mix.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16))
sp=np.abs(V)>.02
print('voz/fundo durante fala dB',20*np.log10((V*.17/vr)[sp].std()/(B*.6)[sp].std()))
for a in range(0,70,5):
    q=slice(a*sr,(a+5)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/(B[q]*.6)[k].std()),1),end=' | ')
