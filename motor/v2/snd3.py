pre=open('snd.py').read().split('# music:')[0].replace('T=70.4','T=63.0');exec(pre)
import t3
nz=lambda d,lo,hi:lp(rng.normal(size=(int(d*sr),2)),[lo,hi],2,'band')
# "Stille Nacht" (F. X. Gruber, 1818, public domain): 24 bars fill the video
G4,A4,E4,D5,B4,C5,F5,E5,F4,D4,C4=67,69,64,74,71,72,77,76,65,62,60
a=[[(0,1.5,G4),(1.5,.5,A4),(2,1,G4)],[(0,3,E4)]];f=[[(0,2,A4),(2,1,A4)],[(0,1.5,C5),(1.5,.5,B4),(2,1,A4)]]
ME=a+a+[[(0,2,D5),(2,1,D5)],[(0,3,B4)],[(0,2,C5),(2,1,C5)],[(0,3,G4)]]+f+a+f+a+[[(0,2,D5),(2,1,D5)],[(0,1.5,F5),(1.5,.5,D5),(2,1,B4)],[(0,3,C5)],[(0,3,E5)],[(0,1,C5),(1,1,G4),(2,1,E4)],[(0,1.5,G4),(1.5,.5,F4),(2,1,D4)],[(0,3,C4)],[(0,3,C5)]]
CHD={'C':(36,[60,64,67]),'G':(31,[59,62,67]),'F':(29,[60,65,69]),'A':(33,[60,64,69])}
HR='CCCCGGCCFFCCFFCCGGACCGCC';bar=2.6;bt=bar/3
def mbox(m,d=2.4):t=tt(d);f=nt(m);return (np.sin(2*np.pi*f*t)+.30*np.sin(2*np.pi*3*f*t)*np.exp(-t*5)+.12*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*12))*np.exp(-t*1.9)*np.minimum(t/.002,1)
for i,(b,h) in enumerate(zip(ME,HR)):
    T0=i*bar;ba,ch=CHD[h];d=bar+1.3;t=tt(d);env=np.minimum(t/.8,1)*np.minimum((d-t)/1.2,1);p=np.zeros((len(t),2))
    for m in ch+[ch[0]+12]:
        for c in(0,1):
            for dt in(-.05,.05):
                ff=nt(m)*2**((dt+(c-.5)*.05)/12);q0=rng.random()*6.28
                for k in range(1,6):p[:,c]+=np.sin(2*np.pi*ff*k*t+q0*k)/k**1.8
    add(M,T0-.2,lp(p,1300)*env[:,None]*(.022+.006*(i>15)));fb=nt(ba+12);add(M,T0,(np.sin(2*np.pi*fb*t)+.3*np.sin(4*np.pi*fb*t))*env*.085)
    for (o,l,m) in b:add(M,T0+o*bt,mbox(m+12),.080,-.12);add(M,T0+o*bt+.012,mbox(m,2.8),.050,.15)
    if i>=4:
        for k,m in enumerate((ch[0],ch[1],ch[2])):add(M,T0+k*bt,bell(m+12,.9,2.0),.018,(-1)**k*.6)
dl=int(bt*.75*sr);D=M.copy()
for rr in(.26,.13,.06):D=np.roll(D,dl,0)[:,::-1];D[:dl]=0;M+=lp(D,3000)*rr
def shim(t0,d,g):
    for i in range(int(d*14)):add(X,t0+rng.random()*d,bell(rng.choice([84,88,91,96,100]),.6),g*rng.uniform(.4,1),rng.uniform(-.9,.9))
add(X,0,boom(),.4);shim(0,2.6,.030)
for i in range(18):add(X,.1+i*.42,lp(rng.normal(size=int(.12*sr)),900)*np.exp(-tt(.12)*30),.12,(-1)**i*.3)   # steps in the sand
w=tt(8);add(X,0,nz(8,150,700)*(np.sin(np.pi*w/8)*(.6+.4*np.sin(w*1.3)))[:,None],.10)
add(X,2.4,whoosh(1.1,True,200,4000,.7),.28);shim(4.2,2.2,.028);add(X,6.6,whoosh(1.2,True,200,5000,.7),.28)
w=tt(3);add(X,7.4,np.sin(2*np.pi*np.cumsum(160+160*(w/3)**2)/sr)*np.sin(np.pi*w/3),.035)
add(X,11.0,whoosh(1.7,True,150,7000,.72),.55);add(X,12.2,boom(1.8,80,32),.45);add(X,12.2,nz(8,900,6000)*(np.minimum(tt(8)/.6,1)*np.minimum((8-tt(8))/1.5,1)*(.6+.4*np.sin(tt(8)*5)))[:,None],.035)
for i in range(17):add(X,15.9+3.4*(i/17),tick(1500),.05)
add(X,20.1,whoosh(1.2,False,120,3000,.45),.30);add(X,22.9,bell(79,1.2),.06);add(X,26.0,whoosh(2.1,True,200,8000,.96),.40);add(X,28.05,boom(2.4,100,30),.65);add(X,28.05,bell(84,3),.13);shim(28.05,1.2,.05)
add(X,29.3,whoosh(1.6,True,150,4000,.6),.30);add(X,33.9,boom(1,80,40),.25);add(X,36.4,whoosh(3.2,False,900,8000,.25),.16);shim(36.6,2.6,.035)
add(X,39.4,whoosh(1.0,False,150,2500,.4),.15);shim(44.4,2.2,.032);add(X,44.6,bell(88,3),.05)
w=tt(12.5);sea=np.sin(np.pi*np.minimum(w/2,1)/2)*np.minimum((12.5-w)/1.5,1)*(.55+.45*np.sin(2*np.pi*w/4.2)**2);add(X,49.8,nz(12.5,180,2200)*sea[:,None],.17)
add(X,55.6,bell(79,1.4),.06);add(X,58.65,bell(91,2.6),.09);add(X,58.65,boom(1.4,80,36),.25);shim(59.7,2.4,.05);add(X,59.8,boom(2),.40);add(X,59.5,whoosh(.7,True,400,8000,.9),.22)
for k in range(3):add(X,59.9+k*.55,bell(72,2.6,2.41)+.5*bell(60,2.6,2.41),.07)   # church bell
r0,v=wf.read('../natal/voz.wav');v=v/32768.;V=np.zeros(N+sr*2)
for i in range(9):
    s=v[int(t3.CUT[i]*r0):int(t3.CUT[i+1]*r0)].copy();n=int(.02*r0);s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);s=sg.resample_poly(s,147,80);j=int((t3.CUT[i]+t3.OFF[i])*sr);V[j:j+len(s)]+=s
V=lp(V[:N],75,2,'high');en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.48*np.clip(en/.05,0,1)
vr=V[np.abs(V)>.01].std();B=M*duck[:,None]*.66+X*(1-.35*(1-duck)/.48)[:,None]*.60
Y=np.tanh((V[:,None]*(.17/vr)+B*.80)*1.05);Y[-int(.3*sr):]*=np.linspace(1,.1,int(.3*sr))[:,None]
wf.write('../natal/mix.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16));sp=np.abs(V)>.02
for a in range(0,60,5):q=slice(a*sr,(a+5)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/(B[q]*.80)[k].std()),1),end=' | ')
