pre=open('snd.py').read().split('# music:')[0].replace('T=70.4','T=63.4');exec(pre)
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
SEC=[(0,4.7,33,[57,60,64,71],.7),(4.7,7.8,29,[57,60,65,67],.6),(7.8,10.0,31,[59,62,67,71],.8),(10.0,12.4,33,[60,64,69,71],.9),(12.4,16.5,28,[59,64,67,71],.7),(16.5,19.0,29,[57,60,65,72],.5),(19.0,23.7,26,[57,62,65,69],.8),(23.7,27.2,28,[59,64,68,71],1.),(27.2,33.7,29,[57,60,65,72],.9),(33.7,37.3,28,[59,64,67,71],.8),(37.3,41.4,33,[57,60,64,71],.6),(41.4,44.5,31,[59,62,67,74],.5),(44.5,49.4,29,[57,60,65,72],.8),(49.4,51.4,29,[60,65,69,72],.7),(51.4,54.2,31,[59,62,67,74],.8),(54.2,58.0,26,[57,62,65,72],.6),(59.6,63.4,33,[57,60,64,71],.6)]
code=open('snd.py').read();body=code[code.index('bt=60/104/2'):code.index('# sfx')];exec(body)
nz=lambda d,lo,hi:lp(rng.normal(size=(int(d*sr),2)),[lo,hi],2,'band')
add(X,0,boom(),.45);add(X,.0,whoosh(1.3,True,150,3000,.9),.25);add(X,1.25,boom(.9,120,45),.5);add(X,1.25,bell(84,1.6),.10);add(X,3.6,bell(79,1),.05)
add(X,3.9,whoosh(1.4,True,200,6000,.8),.5);add(X,6.6,whoosh(1.5,True,150,4000,.75),.40);add(X,7.75,boom(1),.35)
for i in range(14):z=tt(.16);f=rng.uniform(300,700);add(X,7.8+i*.16+rng.random()*.05,np.sin(2*np.pi*np.cumsum(f*(1+1.4*z/.16))/sr)*np.exp(-z*26),.05,rng.uniform(-.8,.8))
add(X,9.2,whoosh(1.2,True,200,5000,.75),.42);add(X,10.1,boom(1),.3)
for i in range(12):add(X,10.2+i*.16,bell([76,79,83,84,88,91][i%6],.5),.035,np.sin(i))
add(X,11.6,whoosh(1.0,True,300,7000,.85),.48);add(X,12.45,boom(1.8),.6);add(X,15.35,bell(76,1.8),.10);add(X,15.2,whoosh(1.2,False,150,2500,.2),.2)
add(X,16.9,whoosh(.95,True,300,8000,.92),.5);z=tt(.7);add(X,17.75,np.sin(2*np.pi*np.cumsum(900*np.exp(-z*5)+80)/sr)*np.exp(-z*6),.16);add(X,17.75,boom(1.6,120,38),.65)
# pressure build
z=tt(7.3);u=z/7.3;pr=(np.sin(2*np.pi*np.cumsum(48+44*u**3)/sr)+.4*np.sin(2*np.pi*np.cumsum(96+90*u**3)/sr))*u**2.4*np.minimum((7.3-z)/.12,1);add(X,19.2,pr,.20);q=nz(7.3,300,2500);add(X,19.2,q*(u**4*(.7+.3*np.sin(2*np.pi*(3+9*u)*z))*np.minimum((7.3-z)/.12,1))[:,None],.22)
add(X,26.5,whoosh(.9,False,150,4000,.08),.35);add(X,26.5,boom(1.2,70,32),.4)
for i in range(4):add(X,27.3+i*.22,bell(64+i*4,.8),.06)
for i in range(5):add(X,28.0+i*.42+.35,bell([72,76,79,81,84][i],.8),.11,(-1)**i*.5);add(X,28.35+i*.42,tick(1800),.10)
add(X,31.3,whoosh(1.65,True,300,5000,.96),.35);z=tt(.5);bz=(np.sign(np.sin(2*np.pi*110*z))+np.sign(np.sin(2*np.pi*116.5*z)))*np.minimum((.5-z)/.1,1)*np.minimum(z/.005,1);add(X,32.95,lp(bz,1400),.10);add(X,32.95,boom(1.0,130,45),.6)
add(X,34.6,whoosh(1.4,True,150,6000,.96),.5);add(X,35.97,boom(2.2,120,32),.95);add(X,35.97,whoosh(1.2,False,200,8000,.03),.45)
add(X,40.3,whoosh(1.4,True,300,3000,.5),.22);add(X,40.6,bell(88,2.2,3.0),.07);add(X,41.4,whoosh(1.8,True,150,3500,.6),.30);add(X,42.5,bell(91,2,3.0),.06)
add(X,44.8,bell(79,1.2),.06);add(X,45.9,whoosh(1.4,True,400,8000,.85),.42);add(X,47.2,boom(1.6),.5)
for s in(47.2,47.8,48.35):add(X,s,bell(81,1.2),.08)
for k in range(8):
    for d,a in((0,1),(.17,.65)):z=tt(.3);add(X,49.5+k*.62+d,np.sin(2*np.pi*np.cumsum(40+45*np.exp(-z*30))/sr)*np.exp(-z*14),.30*a)   # heartbeat
add(X,49.0,whoosh(1.0,False,120,2500,.4),.25);add(X,51.4,bell(77,2.4),.07);add(X,53.8,whoosh(.9,True,200,5000,.7),.3)
for i in range(4):add(X,54.95+i*.4,bell(76,.5),.07)
z=tt(1.6);add(X,56.4,np.sin(2*np.pi*np.cumsum(220+440*(z/1.6)**1.5)/sr)*(z/1.6)**1.2*np.minimum((1.6-z)/.03,1),.09);add(X,56.45,whoosh(1.7,True,300,8000,.97),.38)
add(X,58.15,boom(2.4,115,30),.9);add(X,58.15,whoosh(1.6,False,300,9000,.03),.45);add(X,58.15,bell(84,2.5),.12)
add(X,62.4,whoosh(1.05,True,150,3000,.95),.28)
r0,v=wf.read('../toque/voz.wav');v=v/32768.;V=np.zeros(N+sr*2)
import t2
for i in range(11):
    s=v[int(t2.CUT[i]*r0):int(t2.CUT[i+1]*r0)].copy();n=int(.02*r0);s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);s=sg.resample_poly(s,147,80);j=int((t2.CUT[i]+t2.OFF[i])*sr);V[j:j+len(s)]+=s
V=lp(V[:N],75,2,'high');en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.50*np.clip(en/.05,0,1);g=np.arange(N)/sr
hole=1-np.interp(g,[57.6,58.1,59.4,60.3],[0,1,1,0])*.85
vr=V[np.abs(V)>.01].std();B=M*(duck*hole)[:,None]*.62+X*(1-.35*(1-duck)/.5)[:,None]*.60
Y=np.tanh((V[:,None]*(.17/vr)+B*.78)*1.05);Y[-int(.25*sr):]*=np.linspace(1,.25,int(.25*sr))[:,None]
wf.write('../toque/mix.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16));sp=np.abs(V)>.02
for a in range(0,63,5):q=slice(a*sr,(a+5)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/(B[q]*.78)[k].std()),1),end=' | ')
