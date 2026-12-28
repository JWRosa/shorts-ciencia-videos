# Trilha do video 7: piano lento em re menor, coral grave, silencio depois do clarao; termina em re maior
pre=open('snd.py').read().split('# music:')[0].replace('T=70.4','T=75.0');exec(pre)
import t7
nz=lambda d,lo,hi:lp(rng.normal(size=(int(d*sr),2)),[lo,hi],2,'band')
def piano(m,d=3.2):
    t=tt(d);f=nt(m);y=0
    for h in range(1,9):fh=f*h*math.sqrt(1+.0004*h*h);y=y+np.sin(2*np.pi*fh*t+h)*np.exp(-t*(.9+.45*h))/h**1.25
    return (y+lp(rng.normal(size=len(t)),1800)*np.exp(-t*60)*.15)*np.minimum(t/.004,1)*np.minimum((d-t)/.3,1)
def coro(a,b,ch,g,cut=900):
    d=b-a+1.8;t=tt(d);env=np.minimum(t/1.6,1)*np.minimum((d-t)/1.7,1);p=np.zeros((len(t),2))
    for m in ch:
        for c in(0,1):
            for u in(-.06,.05):
                f=nt(m+u*(1+c*.4))*(1+.0025*np.sin(2*np.pi*(4.6+c*.3)*t+m));ph=2*np.pi*np.cumsum(f)/sr
                for h,w in((1,1),(2,.6),(3,.35),(4,.15),(5,.10)):p[:,c]+=w*np.sin(h*ph+rng.random()*6.28)
    add(M,a-.3,lp(p,cut)*env[:,None]*g)
import math
A=[(0,2.4,[38,50,57,62]),(2.4,8.2,[38,50,53,57]),(8.2,14,[34,46,53,58]),(14,19.3,[41,48,53,57]),(26,32.6,[38,45,53,57]),(32.6,37.2,[37,44,52,56]),(37.2,41.7,[34,46,53,62]),(41.7,48,[33,45,52,61]),(48,51.4,[38,50,53,57]),(51.4,57.6,[31,43,50,58]),(57.6,63.3,[33,45,49,55]),(63.3,65.4,[34,46,53,58]),(65.4,70.2,[43,50,55,59]),(70.2,75,[38,50,57,66])]
for a,b,ch in A:coro(a,b,ch,.012,700 if a<65 else 1300)
PT=[0,2,3,1,2,3,2,1]
for a,b,ch in A:
    v=[x+12 for x in ch[1:]]+[ch[1]+24];n=int((b-a)/.62)
    dens=.55 if a in(32.6,51.4,57.6) else 1.
    for i in range(n):
        if rng.random()<dens:add(M,a+i*.62,piano(v[PT[i%8]%len(v)]),.105*(1. if i%4==0 else .72),.3*np.sin(i))
    add(M,a,piano(ch[0],4.5),.16)
def shim(t0,d,g,ns=(74,78,81,86,90)):
    for i in range(int(d*9)):add(X,t0+rng.random()*d,bell(rng.choice(ns),1.),g*rng.uniform(.4,1),rng.uniform(-.9,.9))
add(X,0,boom(2.2,80,30),.42);add(X,1.2,boom(1.4,80,34),.28);add(X,2.0,whoosh(.8,True,150,3000,.6),.20);add(X,3.3,boom(1.4,90,36),.36);add(X,3.4,bell(69,2),.05);add(X,4.6,whoosh(2.2,True,120,1800,.6),.16)
add(X,8.2,boom(1.,90,40),.22);add(X,13.4,whoosh(.9,True,150,2500,.6),.18)
# clarao: subida, corte, silencio, estrondo atrasado
add(X,18.2,whoosh(1.2,True,300,9000,.97),.34);w=tt(3.6);add(X,19.4,np.sin(2*np.pi*3150*w)*np.exp(-w*1.1)*.5,.022);add(X,19.4,nz(3.,2000,9000)*np.exp(-tt(3.)*1.6)[:,None],.05)
add(X,23.5,boom(3.4,75,22),.85);w=tt(4.2);add(X,23.6,nz(4.2,30,500)*(np.minimum(w/.15,1)*np.exp(-w*.95))[:,None],.75);w=tt(3.);add(X,24.6,nz(3.,400,2800)*((.4+.6*rng.random(len(w)//1100+1).repeat(1100)[:len(w)])*np.sin(np.pi*w/3.))[:,None],.05)
add(X,26.3,bell(81,1.4),.05);add(X,27.0,whoosh(1.1,True,200,4500,.88),.24);add(X,27.95,boom(1.2,90,36),.34)
for i in range(6):add(X,29.5+i*.433,boom(.25,140,80),.16,.2*(-1)**i)
add(X,32.2,bell(74,1.6),.07);w=tt(3.6);add(X,33.4,np.sin(2*np.pi*(1180+160*np.sin(2*np.pi*6*w))*w)*np.sin(np.pi*w/3.6),.010)
for i in range(70):add(X,33.4+3.8*rng.random()**.7,tick(3200),.07*rng.uniform(.4,1),rng.uniform(-.8,.8))
for s in(34.7,35.3,35.8,36.3):add(X,s,whoosh(.5,False,500,5000,.2),.12)
for i in range(18):add(X,37.4+i*.175,bell(62+[0,3,5,7,10,12][i%6]+12*(i%3==0),1.6),.028,np.sin(i*2)*.6)
for i in range(80):add(X,41.95+1.9*(i/80),tick(900+i*14),.035,np.sin(i)*.7)
add(X,43.9,boom(1.4,90,34),.36);add(X,45.5,whoosh(1.4,True,100,2500,.8),.26);add(X,46.8,boom(1.6,70,28),.38)
add(X,47.6,whoosh(.9,False,150,2500,.4),.16);w=tt(14.6);add(X,51.2,nz(14.6,60,420)*(np.minimum(w/1.5,1)*np.minimum((14.6-w)/1.5,1))[:,None],.16)
def sonar(m,g,t):
    w=tt(2.4);add(X,t,np.sin(2*np.pi*nt(m)*w)*np.exp(-w*2.1)*np.minimum(w/.004,1),g);add(X,t+.55,np.sin(2*np.pi*nt(m)*w)*np.exp(-w*3),g*.35,.5)
for s in(51.6,54.2,57.2,60.4,63.2):sonar(86,.055,s)
for s,p in((55.9,-.5),(56.8,.6),(58.3,-.3),(59.6,.4)):add(X,s,boom(1.6,110,30),.26,p);add(X,s,nz(.9,100,900)*np.exp(-tt(.9)*5)[:,None],.22)
for i in range(16):
    s=55.9+i*.42 if i<12 else 60.95+(i-12)*.9;add(X,s,boom(.3,70,44),.14 if i<12 else .10)
add(X,63.4,whoosh(2.,True,150,5000,.8),.24);shim(64.2,1.6,.03);add(X,65.0,boom(2.,70,28),.22);shim(68.6,4.4,.022);add(X,70.2,bell(78,3),.06);add(X,72.0,bell(81,3),.05);add(X,74.0,whoosh(1.,True,150,2500,.9),.14)
_,ref=wf.read('../natal/voz.wav');lv=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean());V=np.zeros(N+sr*2)
for i in range(4):
    r0,v=wf.read(f'../havana/p{i+1}.wav');v=v/32768.;v=v*lv(ref/32768.)/lv(v);n=int(.01*r0);v[:n]*=np.linspace(0,1,n);v[-n:]*=np.linspace(1,0,n);v=sg.resample_poly(v,147,80);j=int(t7.S[i]*sr);V[j:j+len(v)]+=v
V=lp(V[:N],75,2,'high');en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.50*np.clip(en/.05,0,1)
D=M.copy();dl=int(.47*sr)
for rr in(.26,.14):D=np.roll(D,dl,0)[:,::-1];D[:dl]=0;M+=lp(D,2000)*rr
mt=np.interp(np.arange(N)/sr,[0,19.2,19.35,25.2,26.6,75],[1,1,.04,.04,1,1]);M*=mt[:,None]
vr=V[np.abs(V)>.01].std();print('M',M.std(),'X',X.std());M*=.046/M.std();B=M*duck[:,None]*.66+X*(1-.35*(1-duck)/.5)[:,None]*.60
Y=np.tanh((V[:,None]*(.17/vr)+B)*1.05);Y[-int(.3*sr):]*=np.linspace(1,.15,int(.3*sr))[:,None]
wf.write('../havana/mix.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16));sp=np.abs(V)>.02
for a in range(0,72,4):q=slice(a*sr,(a+4)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/B[q][k].std()),1),end=' | ')
