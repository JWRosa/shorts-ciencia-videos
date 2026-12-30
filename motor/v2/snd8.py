# Trilha do video 8: marimba e vidro em sol lidio, compasso 6/8; sino de anel no detector; vazio antes da supernova
pre=open('snd.py').read().split('# music:')[0].replace('T=70.4','T=70.0');exec(pre)
import t8
nz=lambda d,lo,hi:lp(rng.normal(size=(int(d*sr),2)),[lo,hi],2,'band')
def marimba(m,d=1.1):
    t=tt(d);f=nt(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*4.2)+.32*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*13)+.10*np.sin(2*np.pi*f*9.5*t)*np.exp(-t*30)+lp(rng.normal(size=len(t)),2500)*np.exp(-t*110)*.25)*np.minimum(t/.002,1)*np.minimum((d-t)/.1,1)
def vidro(a,b,ch,g,cut=1700):
    d=b-a+1.8;t=tt(d);env=np.minimum(t/1.3,1)*np.minimum((d-t)/1.7,1);p=np.zeros((len(t),2))
    for m in ch:
        for c in(0,1):
            f=nt(m)*(1+(c-.5)*.0016);tr=1+.22*np.sin(2*np.pi*(.7+.11*(m%5))*t+c*1.5+m)
            for h,w in((1,1),(2,.32),(3,.12),(5.02,.05)):p[:,c]+=w*np.sin(2*np.pi*f*h*t+rng.random()*6.28)*tr
    add(M,a-.3,lp(p,cut)*env[:,None]*g)
A=[(0,6,[43,50,59,66]),(6,9.8,[40,52,59,66]),(9.8,14.1,[43,55,62,66]),(14.1,18.8,[45,52,57,61]),(18.8,21,[40,52,55,62]),(21,25.8,[47,54,57,62]),(25.8,28.5,[45,52,55,61]),(28.5,32.4,[43,50,59,66]),(32.4,34.6,[40,47,55,59]),(34.6,40.1,[42,54,57,61]),(40.1,43,[47,54,59,62]),(43,45.2,[43,55,59,66]),(45.2,47.9,[45,52,57,61]),(47.9,50.4,[42,49,54,57]),(50.4,54.3,[40,52,55,59]),(54.3,57.6,[43,50,55,61]),(57.6,60.3,[45,52,57,64]),(60.3,64.5,[47,54,62,66]),(64.5,67.4,[40,52,59,67]),(67.4,70,[43,55,62,66])]
LV={0:1.,6:.6,9.8:.9,14.1:.85,18.8:.45,21:1.,25.8:.25,28.5:.8,32.4:.6,34.6:.55,40.1:.12,43:.7,45.2:1.1,47.9:.35,50.4:.6,54.3:1.1,57.6:1.2,60.3:.7,64.5:1.,67.4:.9}
PA=[0,2,4,1,3,5,2,4,3,5,1,4];bt=.235
for a,b,ch in A:
    vidro(a,b,ch,.016);sc=[x+12 for x in ch[1:]]+[x+24 for x in ch[1:]];n=int(round((b-a)/bt));add(M,a,boom(1.2,70,nt(ch[0]-12)),.12);add(M,a,marimba(ch[0],1.6),.16)
    for i in range(n):
        if (i%12) in(0,2,3,5,6,8,9,11) or LV[a]>=1:add(M,a+i*bt+rng.uniform(-.004,.004),marimba(sc[PA[i%12]%6]),.085*LV[a]*(1.25 if i%6==0 else .8),.5*np.sin(i*1.3))
def zip_(s,p=0,g=.05,f0=5200):   # um neutrino passando
    t=tt(.16);add(X,s,np.sin(2*np.pi*np.cumsum(f0*np.exp(-t*7))/sr)*np.sin(np.pi*t/.16)**2,g,p)
def zips(a,b,rate,g=.02):
    for s in np.arange(a,b,1/rate):zip_(s+rng.uniform(0,1/rate),rng.uniform(-.9,.9),g*rng.uniform(.4,1),rng.uniform(3500,7500))
def shim(t0,d,g,ns=(79,83,86,90,93)):
    for i in range(int(d*11)):add(X,t0+rng.random()*d,bell(rng.choice(ns),.8),g*rng.uniform(.4,1),rng.uniform(-.9,.9))
zips(0,5.6,14,.03);add(X,0,boom(1.8,95,34),.45);add(X,1.2,boom(1.,90,40),.24);add(X,3.4,boom(1.5,100,36),.42);shim(3.4,1.1,.035)
add(X,5.3,whoosh(.9,True,200,5000,.6),.22);add(X,6.1,bell(78,2.4),.09)
for i in range(10):add(X,7.1+i*.13,tick(1500 if i%2 else 1100),.05,(-1)**i*.6)
add(X,8.8,bell(83,2),.06);add(X,9.4,whoosh(1.,True,150,3500,.6),.24);add(X,10.4,boom(1.8,75,32),.40);w=tt(4.4);add(X,9.8,nz(4.4,60,500)*np.sin(np.pi*w/4.4)[:,None],.20)
for i in range(9):add(X,12.1+i*.13,bell(74+[0,2,4,6,7,9,11,12,14][i],.7),.045,-.6+.15*i)
add(X,13.6,whoosh(1.,True,150,3000,.6),.20);zips(14.2,21,16,.026);add(X,15.95,bell(81,2),.07);add(X,18.4,whoosh(.9,True,200,4500,.7),.22)
add(X,20.6,whoosh(.7,True,150,2500,.7),.20);add(X,21.2,boom(1.8,80,30),.55);add(X,23.35,boom(1.4,80,32),.34);zips(23.9,28.4,18,.028);add(X,25.4,whoosh(.7,True,200,4000,.6),.18)
add(X,26.7,tick(500),.12);add(X,28.0,whoosh(1.1,True,100,2500,.6),.26);w=tt(4.2)
for i in range(16):add(X,28.6+i*.24+rng.random()*.1,np.sin(2*np.pi*np.cumsum(rng.uniform(500,1100)*(1+tt(.12)*6))/sr)*np.exp(-tt(.12)*30),.035,rng.uniform(-.8,.8))   # gotas
add(X,30.35,boom(1.6,70,30),.34);w=tt(1.5);add(X,32.55,np.sin(2*np.pi*np.cumsum(620*np.exp(-w*1.1))/sr)*np.sin(np.pi*w/1.5)**.6,.045)
for i in range(12):add(X,32.6+i*.115,tick(1800-i*70),.05)
add(X,34.05,boom(1.5,90,30),.42);w=tt(5.6);add(X,34.4,nz(5.6,70,320)*np.sin(np.pi*w/5.6)[:,None],.12)
for s,m,p in((36.35,78,-.3),(37.6,81,.4),(38.55,85,0)):
    zip_(s-.10,p,.09,6500);w=tt(2.8);add(X,s,(np.sin(2*np.pi*nt(m)*w)+.5*np.sin(2*np.pi*nt(m)*1.502*w)+.25*np.sin(2*np.pi*nt(m)*2.76*w)*np.exp(-w*3))*np.exp(-w*1.5)*np.minimum(w/.01,1),.075,p);add(X,s,boom(1.,110,44),.22)
add(X,39.7,whoosh(1.,False,150,3000,.4),.16);add(X,40.3,bell(66,3),.05);add(X,41.7,whoosh(1.32,True,200,9000,.97),.34)
add(X,43.0,boom(3.,90,24),.80);w=tt(2.8);add(X,43.02,nz(2.8,60,2600)*np.exp(-w*1.7)[:,None],.34);shim(43.1,1.8,.035)
add(X,45.2,whoosh(1.5,True,200,7000,.8),.28);zips(45.6,47.9,26,.032);add(X,46.45,boom(1.3,100,34),.36)
for i in range(25):add(X,47.95+i*.036,bell(74+[0,4,7,9,12][i%5],.5),.035,rng.uniform(-.7,.7))
add(X,48.88,boom(1.3,90,34),.34);add(X,50.3,whoosh(.8,False,150,2500,.4),.16)
add(X,51.0,boom(.4,75,48),.22);add(X,51.35,boom(.4,70,45),.16);add(X,52.2,whoosh(.8,True,200,6000,.85),.26);add(X,52.95,boom(1.8,100,34),.48);zips(53,60.2,20,.028)
for i in range(5):add(X,53.6+i*1.1,boom(.35,75,48),.17);add(X,53.92+i*1.1,boom(.35,70,45),.12)
for i in range(110):add(X,54.3+rng.random()*3.4,tick(rng.uniform(1600,4200)),.035,rng.uniform(-.8,.8))
add(X,57.4,whoosh(1.4,True,200,8000,.8),.28);add(X,60.2,bell(78,2.8),.08);add(X,60.8,bell(83,2.4),.05);add(X,61.8,whoosh(1.5,True,100,3000,.6),.24)
add(X,63.1,bell(86,2.4),.08,-.4);add(X,63.8,bell(90,2.4),.08,.4);add(X,64.5,boom(2.2,80,28),.40);shim(65,4.2,.024);add(X,67.4,bell(79,3),.07);add(X,69.1,whoosh(.9,True,150,3000,.92),.18)
_,ref=wf.read('../natal/voz.wav');lv=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean());V=np.zeros(N+sr*2)
for i in range(4):
    r0,v=wf.read(f'../neutrino/p{i+1}.wav');v=v/32768.;v=v*lv(ref/32768.)/lv(v);n=int(.01*r0);v[:n]*=np.linspace(0,1,n);v[-n:]*=np.linspace(1,0,n);v=sg.resample_poly(v,147,80);j=int(t8.S[i]*sr);V[j:j+len(v)]+=v
V=lp(V[:N],75,2,'high');en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.50*np.clip(en/.05,0,1)
D=M.copy();dl=int(bt*3*sr)
for rr in(.28,.15):D=np.roll(D,dl,0)[:,::-1];D[:dl]=0;M+=lp(D,2400)*rr
vr=V[np.abs(V)>.01].std();print('M',M.std(),'X',X.std());M*=.048/M.std();B=M*duck[:,None]*.66+X*(1-.35*(1-duck)/.5)[:,None]*.60
Y=np.tanh((V[:,None]*(.17/vr)+B)*1.05);Y[-int(.3*sr):]*=np.linspace(1,.15,int(.3*sr))[:,None]
wf.write('../neutrino/mix.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16));sp=np.abs(V)>.02
for a in range(0,68,4):q=slice(a*sr,(a+4)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/B[q][k].std()),1),end=' | ')
