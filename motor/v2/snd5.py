pre=open('snd.py').read().split('# music:')[0].replace('T=70.4','T=74.6');exec(pre)
import t5
_add=add
def add(B,t,s,g=1,pan=0.):_add(B,t5.inv(t) if B is X else t,s,g,pan)
nz=lambda d,lo,hi:lp(rng.normal(size=(int(d*sr),2)),[lo,hi],2,'band')
def pluck(m,d=1.6,br=.5):   # Karplus-Strong, oud-like
    f=nt(m);p=int(sr/f);n=int(d*sr);b=lp(rng.uniform(-1,1,p),6000*br+1500);x=np.zeros(n+p);x[:p]=b
    a=np.zeros(p+2);a[0]=1;a[p]=-.4975;a[p+1]=-.4975;y=sg.lfilter([1.],a,x[:n]);return y*np.exp(-tt(d)[:n]*1.1)*.8
def drum(k):
    t=tt(.45);return (np.sin(2*np.pi*np.cumsum(62+60*np.exp(-t*35))/sr)*np.exp(-t*9)+lp(rng.normal(size=len(t)),500)*np.exp(-t*40)*.4) if k==0 else lp(rng.normal(size=int(.12*sr)),[1800,6000],2,'band')*np.exp(-tt(.12)*45)*.7
# D Phrygian dominant, original phrase
bt=.375;D0=50;SC=[0,1,4,5,7,8,10,12,13,16]
PH=[[0,None,2,3,4,None,3,2],[1,None,2,1,0,None,None,4],[4,None,5,4,3,2,3,None],[2,1,None,0,None,None,2,1],[7,None,6,5,4,None,5,4],[3,2,None,3,4,None,None,None],[5,4,3,2,1,None,2,None],[0,None,None,None,4,None,7,None]]
sec=lambda t:0 if t<4 else 1 if t<18.8 else 2 if t<26 else 3 if t<36.8 else 4 if t<43.5 else 5 if t<48.8 else 6 if t<59.8 else 7
nb=int(T/bt)
for i in range(nb):
    t=i*bt;o=t5.tau(t);s=sec(o);p=PH[(i//8)%8][i%8];lv={0:.8,1:.6,2:.5,3:1.,4:.6,5:1.1,6:.45,7:.9}[s]
    if p is not None and not(58<o<59.8):add(M,t+rng.uniform(-.008,.008),pluck(D0+12+SC[p]),.13*lv,.25*np.sin(i));
    if i%8==0:add(M,t,pluck(D0-12 if (i//8)%4!=3 else D0-11,2.6,.2),.20*lv)
    if s in(0,3,5,7) or(s==1 and o>15):
        if i%8 in(0,3,6):add(M,t,drum(0),.30*lv)
        if i%8 in(2,4,7):add(M,t,drum(1),.10*lv,.3)
for a,b,ch in((0,10,[38,45,50,57]),(10,18.8,[38,46,50,58]),(18.8,26,[39,46,51,58]),(26,36.8,[38,45,54,57]),(36.8,43.5,[43,46,50,58]),(43.5,48.8,[38,45,54,57]),(48.8,59.6,[39,43,51,58]),(59.6,64.2,[43,50,55,58]),(64.2,69,[38,45,54,62])):
    a=t5.inv(a);b=t5.inv(b) if b<69 else T;d=b-a+1.6;t=tt(d);env=np.minimum(t/1.1,1)*np.minimum((d-t)/1.5,1);p=np.zeros((len(t),2))
    for m in ch:
        for c in(0,1):
            f=nt(m)*2**((c-.5)*.09/12);q=rng.random()*6.28
            for h in range(1,7):p[:,c]+=np.sin(2*np.pi*f*h*t+q*h)/h**1.5*(.7+.3*np.sin(2*np.pi*.13*t+h+c))
    add(M,a-.3,lp(p,1200)*env[:,None]*.030)
dl=int(bt*1.5*sr);D=M.copy()
for rr in(.24,.11):D=np.roll(D,dl,0)[:,::-1];D[:dl]=0;M+=lp(D,2600)*rr
def shim(t0,d,g):
    for i in range(int(d*14)):add(X,t0+rng.random()*d,bell(rng.choice([86,90,93,98,102]),.6),g*rng.uniform(.4,1),rng.uniform(-.9,.9))
add(X,0,boom(),.45);add(X,1.75,whoosh(.6,True,300,6000,.6),.22);add(X,3.12,boom(1.4,110,40),.55);shim(3.1,1.,.05)
add(X,3.9,whoosh(1.2,True,200,4000,.6),.26)
for s in(5.75,7.25,9.25):add(X,s,boom(.6,130,60),.30);add(X,s,tick(700),.12)
for i,s in enumerate((12.65,13.35,14.4)):add(X,s,bell([74,78,81][i],1.8),.14,(i-1)*.5);add(X,s,boom(.7,110,50),.25)
for i in range(9):add(X,16.5+i*.13,bell(69+i*2,.5),.05,(-1)**i*.6)
add(X,17.45,boom(1.8,100,34),.55);add(X,18.5,whoosh(.9,True),.22)
for i,s in enumerate((19.05,19.95,20.6)):add(X,s-.15,whoosh(.55,True,500,8000,.6),.24);add(X,s+.15,bell([74,77,81][i],1.4),.08)
for i in range(22):add(X,22.8+1.5*(i/22)**.8,tick(1300+i*40),.06)
add(X,24.3,boom(1.5),.45);add(X,25.1,whoosh(1.2,False,200,6000,.3),.22)
w=tt(11);fire=nz(11,300,3500)*((.5+.5*rng.random(len(w)//900+1).repeat(900)[:len(w)])*np.minimum(w/1.2,1)*np.minimum((11-w)/1.2,1))[:,None];add(X,25.9,fire,.055)
w=tt(1.9);add(X,33.3,np.sin(2*np.pi*np.cumsum(300+120*np.sin(2*np.pi*1.1*w))/sr)*np.sin(np.pi*w/1.9),.035)
for i in range(9):add(X,35.05+i*.12,bell(81+[0,2,5,7,9,12,14,17,19][i],1.),.05,np.sin(i*2))
add(X,36.5,whoosh(1.2,False,100,1800,.4),.30);add(X,39.6,bell(74,1.2),.06);add(X,42.6,boom(.8,140,55),.42);add(X,42.8,boom(.8,120,45),.42)
add(X,43.1,whoosh(1.4,True,150,3500,.6),.28);w=tt(5.4);add(X,43.4,nz(5.4,200,900)*(np.sin(np.pi*w/5.4)*(.6+.4*np.sin(w*1.7)))[:,None],.13)
add(X,48.4,whoosh(1.1,False,150,2500,.4),.22)
for k in range(3):add(X,49.2+k*1.35,bell(55,3.2,2.41)+.4*bell(43,3.2,2.41),.10)
add(X,52.7,whoosh(1.0,True,300,7000,.6),.26);shim(53.2,3.5,.030);add(X,58.1,boom(1.5,100,36),.55)
add(X,62.6,whoosh(1.7,True,200,8000,.95),.36);add(X,64.3,boom(2.2,95,32),.55);shim(64.3,2.6,.045);add(X,64.3,bell(86,3),.10);add(X,67.6,whoosh(1.3,True,150,3000,.95),.22)
shim(6.9,.01,0)
for q in range(14):_add(X,7.2+rng.random()*1.1,bell(rng.choice([86,90,93,98,102]),.6),.035,rng.uniform(-.9,.9))
_add(X,4.0,whoosh(1.1,True,150,3000,.6),.18);_add(X,7.55,bell(86,2.2),.07)
_,ref=wf.read('../natal/voz.wav');lv=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean());V=np.zeros(N+sr*2)
for i in range(4):
    r0,v=wf.read(f'../magos/p{i+1}.wav');v=v/32768.;v=v*lv(ref/32768.)/lv(v);n=int(.01*r0);v[:n]*=np.linspace(0,1,n);v[-n:]*=np.linspace(1,0,n);v=sg.resample_poly(v,147,80);j=int(t5.S[i]*sr);V[j:j+len(v)]+=v
V=lp(V[:N],75,2,'high');en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.50*np.clip(en/.05,0,1)
vr=V[np.abs(V)>.01].std();print('M',M.std(),'X',X.std());M*=.050/M.std();B=M*duck[:,None]*.66+X*(1-.35*(1-duck)/.5)[:,None]*.60
Y=np.tanh((V[:,None]*(.17/vr)+B*1.08)*1.05);Y[-int(.3*sr):]*=np.linspace(1,.15,int(.3*sr))[:,None]
wf.write('../magos/mix5.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16));sp=np.abs(V)>.02
for a in range(0,70,5):q=slice(a*sr,(a+5)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/(B[q]*1.08)[k].std()),1),end=' | ')
