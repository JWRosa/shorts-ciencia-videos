# Trilha do video 6: pulso de relogio (1 por segundo), orgao em mi menor, glissando de Shepard descendo; termina em maior
pre=open('snd.py').read().split('# music:')[0].replace('T=70.4','T=71.4');exec(pre)
import t6
nz=lambda d,lo,hi:lp(rng.normal(size=(int(d*sr),2)),[lo,hi],2,'band')
def pad(a,b,ch,g,cut=1100,at=1.2):
    d=b-a+1.6;t=tt(d);env=np.minimum(t/at,1)*np.minimum((d-t)/1.5,1);p=np.zeros((len(t),2))
    for m in ch:
        for c in(0,1):
            f=nt(m)*2**((c-.5)*.07/12)
            for h,w in((1,1),(2,.55),(3,.18),(4,.30),(6,.10),(8,.10)):p[:,c]+=w*np.sin(2*np.pi*f*h*t+rng.random()*6.28)*(.8+.2*np.sin(2*np.pi*(.09+.03*h)*t+c*2))
    add(M,a-.3,lp(p,cut)*env[:,None]*g)
E_=[(0,6.4,[40,52,59,66]),(6.4,12.6,[36,52,55,59]),(12.6,16.1,[33,52,57,60]),(16,20.4,[40,47,55,64]),(20.4,28.5,[41,48,56,65]),(28.5,34.6,[36,52,55,67]),(34.6,38,[43,50,59,66]),(38,40.9,[42,49,57,64]),(40.9,48.3,[36,52,59,66]),(48.3,54.3,[41,47,53,60]),(54.3,59.5,[40,52,55,59]),(59.5,64.4,[35,47,54,57]),(64.9,71.4,[43,50,59,62,69])]
for a,b,ch in E_:pad(a,b,ch,.026 if a<64 else .034,900 if a<64 else 1600,1.2 if a<64 else .8)
def organ(m,d=.9):t=tt(d);f=nt(m);return sum(w*np.sin(2*np.pi*f*h*t) for h,w in((1,1),(2,.5),(4,.25),(8,.08)))*np.exp(-t*3.2)*np.minimum(t/.02,1)
for a,b,ch in E_:   # arpejo em tercinas, 60 bpm
    n=int((b-a)*3);s=[x+12 for x in ch[1:]]+[ch[-1]+19 if a>64 else ch[1]+24]
    lv={0:.6,20.4:.25,34.6:.35,38:.8,40.9:1.0,48.3:.15,54.3:1.0,59.5:1.1}.get(a,.55)
    for i in range(n):add(M,a+i/3,organ(s[[0,2,1,3,2,1][i%6]%len(s)]),.050*lv,.45*np.sin(i*1.7))
for i in range(1,64):   # tique-taque, um por segundo
    lv=1.5 if 54.3<i<64.4 or 40.8<i<48 else .5;add(X,i,tick(1900 if i%2 else 1400),.10*lv,.2*(-1)**i)
    if i>12 and not 48<i<54:add(M,i,boom(.35,80,42),.10*(1.8 if i>=54 else 1))
def shep(a,d,g,sp=.10):   # queda sem fim
    t=tt(d);y=0
    for k in range(7):x=(k-sp*t)%7;f=45*2**x;y=y+np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-((x-3)/1.4)**2)
    add(X,a,y*np.minimum(t/1.5,1)*np.minimum((d-t)/.8,1),g)
shep(.2,6.4,.035);shep(12.7,3.6,.05,.25);shep(34.4,4,.035,.15);shep(59.3,5.1,.055,.35)
def shim(t0,d,g,ns=(79,83,86,90,93)):
    for i in range(int(d*12)):add(X,t0+rng.random()*d,bell(rng.choice(ns),.8),g*rng.uniform(.4,1),rng.uniform(-.9,.9))
add(X,0,boom(2.2,90,30),.5);add(X,1.45,boom(1.2,80,36),.30);add(X,1.9,boom(1.6,80,32),.36)
add(X,5.9,whoosh(1.1,True,150,3000,.6),.24)
for i in range(9):
    te=6.6+.34*(1.42**i-1)/.42
    if te<12.2:add(X,te,bell(88-i*4,1.4),.075*(1-i*.08))
add(X,12.2,whoosh(1.0,True,200,5000,.6),.28);add(X,15.5,whoosh(1.0,True,200,4000,.6),.24)
add(X,18.0,whoosh(1.1,True,300,7000,.85),.28);add(X,18.9,boom(1.5,120,36),.55)
for s in(21.5,23.0):add(X,s,whoosh(.6,False,200,2500,.3),.22)
w=tt(4.2);add(X,23.6,np.sin(2*np.pi*np.cumsum(70+260*(w/4.2)**2.5)/sr)*np.sin(np.pi*w/4.2)**.7*(.7+.3*np.sin(2*np.pi*13*w)),.055);add(X,25.4,boom(1.4,110,36),.42);add(X,27.0,whoosh(.9,True,500,8000,.5),.18)
shim(28.5,2.6,.030);add(X,30.7,whoosh(1.4,True,150,7000,.8),.32);add(X,31.9,boom(2.2,70,28),.5)
add(X,34.8,whoosh(1.0,True,100,1500,.85),.25);add(X,35.65,boom(1.8,60,30),.34);add(X,35.75,bell(79,2.5),.05)
for i in range(12):add(X,38.15+i*.05,bell(83+[0,3,7,10,12,15][i%6],.6),.035,np.sin(i))
add(X,39.25,whoosh(1.2,False,150,4000,.3),.26);add(X,39.95,boom(1.2,100,34),.36)
add(X,43.7,boom(1.6,90,36),.40);add(X,43.8,bell(76,2.2),.09)
for s in(45.2,46.3):add(X,s,whoosh(.7,True,300,7000,.55),.32);add(X,s+.65,bell(76,1.6),.08)
add(X,47.8,whoosh(.9,False,200,3000,.3),.18);add(X,49.8,boom(1.8,75,30),.36);shim(49.8,.6,.03)
add(X,51.3,whoosh(.8,True,400,7000,.6),.18);w=tt(1.);add(X,52.5,nz(1.,800,5000)*((w/1.)**2*(rng.random(len(w)//700+1).repeat(700)[:len(w)]>.4))[:,None],.10);add(X,53.4,boom(1.5,110,34),.48);shim(53.4,.6,.03,(70,73,79))
for i in range(60):
    k=np.interp(i/60,[(lambda x:x*x*(3-2*x))(q/200) for q in range(201)],np.linspace(55.2,58.5,201));add(X,k,tick(1500+i*22),.055,.3*np.sin(i))
add(X,58.5,boom(1.5,90,34),.45);add(X,58.5,bell(83,2),.09)
add(X,63.0,whoosh(1.4,True,150,8000,.93),.42);add(X,64.36,boom(2.4,80,28),.50);shim(65.0,3.,.028,(74,79,81,86,90));add(X,67.0,bell(86,3),.05);add(X,70.3,whoosh(1.1,True,150,3000,.9),.20)
_,ref=wf.read('../natal/voz.wav');lv=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean());V=np.zeros(N+sr*2)
for i in range(4):
    r0,v=wf.read(f'../buraco/p{i+1}.wav');v=v/32768.;v=v*lv(ref/32768.)/lv(v);n=int(.01*r0);v[:n]*=np.linspace(0,1,n);v[-n:]*=np.linspace(1,0,n);v=sg.resample_poly(v,147,80);j=int(t6.S[i]*sr);V[j:j+len(v)]+=v
V=lp(V[:N],75,2,'high');en=np.sqrt(np.maximum(sg.sosfiltfilt(sg.butter(1,3,'low',fs=sr,output='sos'),V**2),0));duck=1-.50*np.clip(en/.05,0,1)
D=M.copy();dl=int(.5*sr)
for rr in(.28,.14):D=np.roll(D,dl,0)[:,::-1];D[:dl]=0;M+=lp(D,2200)*rr
vr=V[np.abs(V)>.01].std();print('M',M.std(),'X',X.std());M*=.050/M.std();B=M*duck[:,None]*.66+X*(1-.35*(1-duck)/.5)[:,None]*.60
Y=np.tanh((V[:,None]*(.17/vr)+B*1.0)*1.05);Y[-int(.3*sr):]*=np.linspace(1,.15,int(.3*sr))[:,None]
wf.write('../buraco/mix.wav',sr,(Y/np.abs(Y).max()*.9*32767).astype(np.int16));sp=np.abs(V)>.02
for a in range(0,69,4):q=slice(a*sr,(a+4)*sr);k=sp[q];print(a,round(20*np.log10((V[q]*.17/vr)[k].std()/B[q][k].std()),1),end=' | ')
