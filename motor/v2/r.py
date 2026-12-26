import sys,os,math,ctypes,subprocess
import numpy as np, cv2, cairocffi as cairo
from words import CAP
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30; CX,CY=540.,790.
L=ctypes.CDLL('./fx.so'); F=ctypes.c_float; I=ctypes.c_int
def P(a): return a.ctypes.data_as(ctypes.c_void_p)
f32=lambda a:np.ascontiguousarray(a,np.float32)
rng=np.random.default_rng(5)
CY_=np.array([.22,.78,1.0]);VI=np.array([.62,.30,1.0]);AM=np.array([1.0,.60,.18]);PK=np.array([1.0,.25,.55]);WH=np.array([.85,.93,1.0]);GR=np.array([.25,1.0,.65])
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ss(a,b,x): x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def eo(a,b,x): return 1-(1-cl((x-a)/(b-a)))**3
def win(t,a,b,i=.3,o=.3): return ss(a,a+i,t)*(1-ss(b-o,b,t))
def lerp(a,b,k): return a+(b-a)*k
def cam(pos,tgt,roll=0.,f=1400.):
    pos=np.array(pos,float);z=np.array(tgt,float)-pos;z/=np.linalg.norm(z)
    x=np.cross([0,1,0],z);x/=np.linalg.norm(x);y=np.cross(z,x)
    c,s=math.cos(roll),math.sin(roll); return (np.stack([c*x+s*y,-s*x+c*y,z]).astype(np.float32),pos.astype(np.float32),f)
def proj(Q,C):
    R,p,f=C;q=(Q-p)@R.T;z=q[:,2];zz=np.maximum(z,1e-3);return CX+f*q[:,0]/zz,CY-f*q[:,1]/zz,z,f/zz
def draw(B,Q,col,size,C,C0=None,Q0=None,near=.05,focus=None,coc=0.,maxr=26.,fog=None):
    """col (n,3) or (3,), size world radius (scalar/array); C0/Q0 = previous state for motion blur"""
    Q=np.asarray(Q,np.float32);x,y,z,k=proj(Q,C);r=size*k
    ok=(z>near)&(x>-500)&(x<W+500)&(y>-500)&(y<H+500)
    amp=np.ones_like(z)
    if focus:
        extra=coc*np.abs(k-C[2]/focus); r2=np.sqrt(r*r+extra*extra); amp=np.clip((np.maximum(r,.8)/np.maximum(r2,.8))**1.5,.03,1); r=r2
    amp=amp*np.clip((z-near)/(near*4),0,1)
    if fog: amp=amp*np.exp(-np.maximum(z-fog[0],0)/fog[1])
    r=np.minimum(r,maxr)
    if C0 is not None or Q0 is not None:
        x0,y0,z0,_=proj(Q if Q0 is None else np.asarray(Q0,np.float32),C if C0 is None else C0); ok&=z0>near
        x0=x+(x0-x)*.6;y0=y+(y0-y)*.6
    else: x0,y0=x,y
    c=np.broadcast_to(np.asarray(col,np.float32),(len(Q),3))[ok]*amp[ok,None]
    dots(B,x0[ok],y0[ok],x[ok],y[ok],r[ok],c)
def dots(B,x0,y0,x,y,r,c):
    n=len(x)
    if n: 
        a=[f32(v) for v in(x0,y0,x,y,np.broadcast_to(r,(n,)),np.broadcast_to(c,(n,3)))]
        L.splat(P(B),W,H,n,*[P(v) for v in a])
def glow(B,x,y,r,c,a=1.):
    c=np.array(c)
    for k,m in((1,.9),(2.4,.25),(5,.07)): dots(B,[x],[y],[x],[y],r*k,c[None]*a*m)
def rotY(Q,a):
    c,s=math.cos(a),math.sin(a);return Q@np.array([[c,0,-s],[0,1,0],[s,0,c]],np.float32)
def rotX(Q,a):
    c,s=math.cos(a),math.sin(a);return Q@np.array([[1,0,0],[0,c,s],[0,-s,c]],np.float32)
def sph(n):
    v=rng.normal(size=(n,3));return v/np.linalg.norm(v,axis=1,keepdims=True)
# ---------------- orbitals (true hydrogen |psi|^2 sampling)
NO=46000
def orbital(fn,rmax,n):
    out=[];sg=[];mx=0
    q=(rng.random((400000,3))*2-1)*rmax; mx=(fn(q)**2).max()
    while sum(map(len,out))<n:
        q=(rng.random((900000,3))*2-1)*rmax;p=fn(q);k=rng.random(len(q))*mx<p*p
        out.append(q[k]);sg.append(p[k])
    q=np.concatenate(out)[:n];s=np.sign(np.concatenate(sg)[:n]); return (q/np.sqrt((q**2).sum(1).mean())).astype(np.float32),s
rr=lambda q:np.sqrt((q**2).sum(1))+1e-9
o1=lambda q:(lambda r:(1-r/12)*np.exp(-r/4)*(3*q[:,1]**2-r*r))(rr(q))      # 4d z2
o2=lambda q:np.exp(-rr(q)/4)*q[:,0]*q[:,1]*q[:,2]                          # 4f xyz
o3=lambda q:(lambda r:np.exp(-r/4)*(5*q[:,1]**3-3*q[:,1]*r*r))(rr(q))      # 4f z3
if not os.path.exists('orb.npz'):
    d={}
    for i,(f,m) in enumerate([(o1,30),(o2,30),(o3,30)]):
        q,s=orbital(f,m,NO); key=np.arctan2(q[:,2],q[:,0])+10*np.round(q[:,1]*2); o=np.argsort(key); d[f'q{i}']=q[o];d[f's{i}']=s[o]
    np.savez('orb.npz',**d)
_d=np.load('orb.npz');OQ=[_d[f'q{i}'] for i in range(3)];OS=[_d[f's{i}'] for i in range(3)]
OC=[np.where(s[:,None]>0,CY_,VI*1.15) for s in OS]; OC[1]=np.where(OS[1][:,None]>0,CY_,PK); OC[2]=np.where(OS[2][:,None]>0,CY_,AM)
jit=rng.normal(size=(NO,3)).astype(np.float32); ph=rng.random(NO).astype(np.float32)*6.283
def orb_state(t,seq):
    """seq: list of (time, idx) morph starts"""
    i=seq[0][1];q=OQ[i];c=OC[i]
    for (tm,j) in seq[1:]:
        k=ss(tm,tm+1.1,t)
        if k>0:
            q=lerp(q,OQ[j],k)+jit*(.22*math.sin(math.pi*k)); c=lerp(c,OC[j],k)
    return q,c
def orbital_draw(B,t,seq,dist,g=1.,spin=.45,pulse=1.,prev=None,tilt=.32):
    def st(tt,d):
        q,c=orb_state(tt,seq); q=q+jit*.022*np.sin(tt*5+ph)[:,None].astype(np.float32)
        return rotY(q,spin*tt),c,cam((0,d*math.sin(tilt),-d*math.cos(tilt)),(0,0,0),.10*math.sin(tt*.5))
    q,c,C=st(t,dist); q0,_,C0=st(t-1/60,dist if prev is None else prev)
    tw=.65+.35*np.sin(t*7+ph*3)
    draw(B,q,c*(.30*g*pulse*tw)[:,None],.0065,C,C0,q0,focus=max(dist-.35,.3),coc=.05,maxr=12)
    x,y,z,k=proj(np.zeros((1,3),np.float32),C); 
    if dist>.3: glow(B,x[0],y[0],10,WH,.8*g*pulse)
DUST=(rng.random((5000,3))*2-1).astype(np.float32)*np.array([5,8,8],np.float32)
def dust(B,C,C0,g=1.,col=WH,sc=1.): draw(B,DUST*sc,col*(.35*g),.006*sc,C,C0,focus=4*sc,coc=.04,maxr=9)
# ---------------- 1 hook
S1=[(0,0),(2.0,1),(4.2,2)]
def d1(t): return 3.6-.75*ss(0,5.6,t)-2.75*ss(5.7,6.95,t)**2
def s1(B,t):
    g=1-ss(6.75,7.1,t); d=d1(t)
    orbital_draw(B,t,S1,d,g,pulse=1+1.2*math.exp(-t*3)*0+.5*ss(5.9,6.8,t),prev=d1(t-1/60))
    C=cam((0,0,-d*2),(0,0,0));C0=cam((0,0,-d1(t-1/60)*2),(0,0,0));dust(B,C,C0,g)
# ---------------- 2 microscope: dive onto graphene lattice
a1=np.array([math.sqrt(3),0]);a2=np.array([math.sqrt(3)/2,1.5])
ij=np.stack(np.meshgrid(np.arange(-90,91),np.arange(-90,91)),-1).reshape(-1,2)
LA=np.concatenate([ij@np.stack([a1,a2]),ij@np.stack([a1,a2])+[0,1.]]);LA-= [0,0]
LA=LA[np.hypot(*LA.T)<75];LA=np.stack([LA[:,0],LA[:,1],np.zeros(len(LA))],1).astype(np.float32)
hz=rng.normal(size=(26000,3)).astype(np.float32)
def h2(t): return 70*math.exp(-math.log(70/.95)*ss(6.6,10.9,t)**.85)
def c2(t):
    h=h2(t);k=1-ss(7.5,10.6,t);a=.5*(t-6.7)*.5;d=h*1.15*k
    return cam((d*math.sin(a),-d*math.cos(a)-.0001,-h),(0,0,0),a*.6)
def s2(B,t):
    g=win(t,6.65,12.75,.4,.45);h=h2(t);C=c2(t);C0=c2(t-1/60)
    q=LA.copy();q[:,2]=.35*np.sin(q[:,0]*.22+t*1.3)*np.cos(q[:,1]*.2)*min(1,h/12)
    x,y,z,k=proj(q,C);big=.36*k
    far=big<24
    fade=1-ss(10.2,11.2,t)*.75
    col=np.where((np.arange(len(q))%7==0)[:,None],AM*.8+WH*.2,AM)*(.62*g*fade)
    draw(B,q[far],col[far],.30,C,C0,maxr=60,fog=(h*1.2,h*.9+3))
    nb=np.where(~far&(x>-400)&(x<W+400)&(y>-400)&(y<H+400))[0]
    if len(nb): dots(B,x[nb],y[nb],x[nb],y[nb],np.minimum(big[nb],420),AM*(.5*g*fade)*np.ones((len(nb),1)))
    # electron haze: only a blur, never a dot
    e=ss(9.6,11.0,t)*g
    if e>0:
        n=len(hz);r=hz/np.linalg.norm(hz,axis=1,keepdims=True)*(np.abs(rng.normal(size=(n,1)))*.24+.06)
        r=rotX(r,t);draw(B,r,CY_*(.20*e),.0035,C,focus=h,coc=.02,maxr=10)
# ---------------- 3 proton, dive, earth, point
NP=26000
pd=sph(NP).astype(np.float32);pr=(rng.random(NP)**(1/2.2)).astype(np.float32);pa=rng.random(NP)*6.283
def proton(B,t,d,d0,g,fade=1.):
    def Q(tt):
        w=1+.10*np.sin(4*pd[:,0]+tt*3)*np.cos(5*pd[:,1]-tt*2.3)
        q=pd*(pr*w)[:,None];a=(1.6-pr)*tt*1.3;c,s=np.cos(a),np.sin(a)
        return np.stack([c*q[:,0]+s*q[:,2],q[:,1]+.05*np.sin(tt*4+pa),c*q[:,2]-s*q[:,0]],1)
    C=cam((0,.4*d*.3,-d),(0,0,0),t*.05);C0=cam((0,.4*d0*.3,-d0),(0,0,0),t*.05)
    col=lerp(AM,PK,(pr[:,None]*.8)); draw(B,Q(t),col*(.085*g*fade*(.35+1.5*pr**3))[:,None],.008,C,C0,Q(t-1/60),focus=max(d-.5,.3),coc=.05,maxr=12)
    qs=[]
    for i,cc in enumerate((np.array([1,.35,.2]),np.array([.3,1,.45]),np.array([.35,.5,1]))):
        f=lambda tt:np.array([.42*math.sin(tt*2.1+i*2.09),.34*math.cos(tt*1.7+i*2.09+.5),.4*math.cos(tt*2.1+i*2.09)],np.float32)
        ts=np.linspace(0,.5,26);tr=np.array([f(t-a) for a in ts]);draw(B,tr,cc*(np.exp(-ts*6)*.55*g*fade)[:,None],.05,C,maxr=60);qs.append(f(t))
        x,y,z,k=proj(tr[:1],C); 
        if z[0]>.3:glow(B,x[0],y[0],min(.06*k[0],60),cc*.8+.12,.8*g*fade)
    qs=np.array(qs)   # gluon strings
    for i in range(3):
        a,b=qs[i],qs[(i+1)%3];s=np.linspace(0,1,160)[:,None];wv=np.stack([np.sin(s[:,0]*38+t*18),np.cos(s[:,0]*38+t*18),np.sin(s[:,0]*30-t*14)],1)*.045*np.sin(s*np.pi)
        draw(B,a+(b-a)*s+wv,WH*(.17*g*fade),.010,C,maxr=12)
def d3(t): return 2.9+26*(1-ss(12.35,13.5,t))**3-.5*ss(13.5,15.8,t)-2.36*ss(15.75,16.9,t)**2
TH=np.linspace(0,2*np.pi,420,endpoint=False)
RG=np.stack([np.cos(TH),np.sin(TH),0*TH],1).astype(np.float32)
TUN=np.stack([np.cos(a:=rng.random(9000)*6.283)*(r_:=1.5+rng.random(9000)**.6*7),np.sin(a)*r_,rng.random(9000)*84-4],1).astype(np.float32)
# exponent travelled: 15 -> 22; gate k at z=10*(k-15)
def ex(t): return 15+ .6*ss(16.3,17.5,t)+ 6.4*ss(17.2,19.35,t)
def z3(t): return (ex(t)-15)*10
def dive(B,t):
    g=win(t,16.5,20.9,.5,.5)
    if g<=0:return
    z=z3(t);z0=z3(t-1/60);mk=lambda z,t:cam((.25*math.sin(t*2),.2*math.cos(t*1.7),z-6),(0,0,z+6),t*.35)
    C,C0=mk(z,t),mk(z0,t-1/60)
    draw(B,TUN,lerp(CY_,VI,rng.random((1,1)))*0+CY_*(.55*g),.014,C,C0,fog=(8,16),maxr=9)
    for k in range(8):
        zz=k*10.;dz=zz-(z-6)
        if dz<.2 or dz>48:continue
        col=lerp(AM,CY_,k/7.)
        for rad,m in((1.9,1.),(2.02,.35),(1.7,.2)): draw(B,RG*rad+[0,0,zz],col*(.75*m*g),.018,C,C0,fog=(10,14),maxr=14)
    x,y,zc,k=proj(np.array([[0,0,70.]],np.float32),C); e=ss(18.4,19.3,t)*g; glow(B,x[0],y[0],5+9*e,CY_,.3+1.2*e)
if not os.path.exists('earth.npy'):
    from global_land_mask import globe
    n=52000;i=np.arange(n)+.5;y=1-2*i/n;a=i*2.399963;r=np.sqrt(1-y*y);q=np.stack([r*np.cos(a),y,r*np.sin(a)],1)
    lat=np.degrees(np.arcsin(y));lon=np.degrees(np.arctan2(q[:,2],q[:,0]));np.save('earth.npy',np.c_[q,globe.is_land(np.clip(lat,-89.9,89.9),lon)])
E_=np.load('earth.npy').astype(np.float32);EQ=E_[:,:3];EL=E_[:,3]>.5
def earth(B,t):
    g=ss(20.45,21.0,t)
    if g<=0 or t>24.9:return
    imp=ss(23.75,24.8,t);sc=(1-imp)**1.5+.0005
    app=.6+.4*eo(20.45,21.3,t)
    def Q(tt,s):
        a=.16*(tt-20.5)+2.3;return rotX(rotY(EQ,a),-.12)*s
    C=cam((0,0,-4.35+.25*ss(20.5,24,t)),(0,0,0),.12)
    q=Q(t,sc*app);nz=-q[:,2]/(sc*app);vis=np.clip(nz*3+.35,0.05,1)
    col=np.where(EL[:,None],np.array([.35,1,.75])*.85,np.array([.10,.32,.9])*.42)*(vis*g*(1+3*imp))[:,None]
    sp=ss(23.8,24.6,t)*jit[:1]*0
    draw(B,q,col*.5,.0075*max(sc,.25),C,None,Q(t-1/60,((1-ss(23.75,24.8,t-1/60))**1.5+.0005)*app),maxr=8)
    s=win(t,21.6,23.9,.3,.2)   # the "electron" on the surface
    if s>0:
        x,y,z,k=proj(np.array([[.28,.42,-.86]],np.float32)*app,C);glow(B,x[0],y[0],3.5+1.5*math.sin(t*9),CY_,1.6*s)
EPT=(540.,790.)
def point(B,t):
    g=ss(24.5,24.85,t)*(1-ss(27.0,27.7,t))
    if g>0:
        fl=math.exp(-max(t-24.8,0)*5)*(t>24.7);glow(B,CX,CY,3.2+26*fl,WH,(1.3+2*fl)*g)
        k=cl((t-24.85)/1.6)
        if 0<k<1:dots(B,CX+RG[:,0]*(k**.5*620),CY+RG[:,1]*(k**.5*620),CX+RG[:,0]*(k**.5*620),CY+RG[:,1]*(k**.5*620),1.4,CY_*(.4*(1-k)**1.5))
def s3(B,t):
    if t<17.1: proton(B,t,d3(t),d3(t-1/60),win(t,12.4,17.1,.4,.4))
    if t<17:
        d=d3(t);dust(B,cam((0,0,-d*2),(0,0,0)),cam((0,0,-d3(t-1/60)*2),(0,0,0)),win(t,12.4,17,.3,.4)*.7,AM)
    dive(B,t);earth(B,t);point(B,t)
# ---------------- 4 what it does
DV=(rng.random((42000,3))*2-1).astype(np.float32)*np.array([2.3,3.6,1.5],np.float32);DS=rng.random(42000).astype(np.float32)
def ghost(t): u=t-26.7;return np.array([1.05*math.sin(u*2.0),.95*math.sin(u*2.9+.4),.35*math.cos(u*2.2)],np.float32)*ss(26.9,27.6,t)
def unseen(B,t):
    g=ss(26.6,27.5,t)*(1-ss(30.0,30.6,t))
    if g<=0:return
    def Q(tt):
        q=DV.copy();e=np.zeros(len(q),np.float32)
        for lag in(0,.07,.15,.25,.37,.5):
            p=ghost(min(tt,29.4)-lag);d=q-p;r2=(d*d).sum(1);w=np.exp(-r2/.085)*(1-lag*1.5);q=q+d*(w*.75)[:,None];e+=w
        b=max(tt-29.4,0)
        if b>0:
            d=q-ghost(29.4);r=np.sqrt((d*d).sum(1))+.05;q=q+d/r[:,None]*((1-math.exp(-b*4))*2.6/(r+.35))[:,None]
        return q,e
    C=cam((.4*math.sin(t*.4),.2,-4.6),(0,0,0));q,e=Q(t);q0,_=Q(t-1/60);b=math.exp(-max(t-29.4,0)*3.5)*(t>=29.4)
    col=(np.array([.16,.22,.42])*(.35+.5*DS[:,None])+CY_*(e[:,None]*1.0)+(CY_*.10+VI*.08)*b)*g
    draw(B,q,col*.8,.0075,C,None,q0,focus=4.6,coc=.05,maxr=9)
    if b>.02: x,y,z,k=proj(ghost(29.4)[None],C);glow(B,x[0],y[0],60*b+5,CY_*.6+WH*.4,1.8*b)
def tube(B,t):
    g=win(t,30.2,35.35,.5,.4)
    if g<=0:return
    a=-.95+.42*(t-30.2)*.55;C=cam((4.75*math.sin(a)-.1,.95-.12*(t-30),-4.75*math.cos(a)),(.05,0,0),.0);C0=None
    # glass envelope (Crookes style: narrow neck, bulb)
    x=np.linspace(-1.55,1.55,150);r=.30+.42*(1/(1+np.exp(-(x-.75)*9)));r=np.where(x>1.35,r*np.sqrt(np.clip(1-((x-1.35)/.21)**2,0,1)),r);r=np.where(x<-1.45,r*np.sqrt(np.clip(1-((-1.45-x)/.11)**2,0,1)),r)
    th=np.linspace(0,2*np.pi,72,endpoint=False);X,T=np.meshgrid(x,th);R=np.broadcast_to(r,X.shape)
    q=np.stack([X.ravel(),(R*np.cos(T)).ravel(),(R*np.sin(T)).ravel()],1).astype(np.float32)
    n=np.stack([0*X.ravel(),np.cos(T).ravel(),np.sin(T).ravel()],1);v=C[1]-q;v/=np.linalg.norm(v,axis=1,keepdims=True);rim=(1-np.abs((n*v).sum(1)))**2.2
    draw(B,q,np.array([.4,.65,1.])*(rim*.55*g+.012*g)[:,None],.0062,C,maxr=6)
    on=ss(30.9,31.3,t)*(.9+.1*math.sin(t*50));df=.36*math.sin((t-32.2)*2.6)*ss(32.2,32.8,t)
    hd=cl((t-30.9)/.5);n=2600;s=rng.random(n)*hd;bx=-1.35+2.83*s;by=np.where(bx>-.15,df*np.clip(bx+.15,0,None)**1.5*.62,0)
    j=rng.normal(size=(n,2))*.011
    draw(B,np.stack([bx,by+j[:,0],j[:,1]],1),GR*(.34*on*g),.009,C,maxr=9)
    draw(B,np.stack([bx[:900],by[:900],0*bx[:900]],1),WH*(.4*on*g),.006,C,maxr=7)
    for sy in(-1,1):   # deflection plates
        gx,gz=np.meshgrid(np.linspace(-.35,.2,30),np.linspace(-.16,.16,14));pq=np.stack([gx.ravel(),0*gx.ravel()+sy*.2,gz.ravel()],1)
        ch=ss(32.1,32.6,t);cc=lerp(np.array([.5,.55,.65]),(PK if sy*df>0 else CY_),ch*min(1,abs(df)*4));draw(B,pq,cc*(.30*g),.008,C,maxr=6)
    cq=np.stack([0*TH-1.36,.12*np.cos(TH),.12*np.sin(TH)],1);draw(B,cq,AM*(.7*g*on),.012,C,maxr=9)
    if hd>=1:
        ey=df*(1.48+.15)**1.5*.62;x_,y_,z_,k_=proj(np.array([[1.48,ey,0]],np.float32),C);glow(B,x_[0],y_[0],20,GR*.8+.2,2*on*g)
        pp=rng.normal(size=(500,2))*.10;draw(B,np.stack([0*pp[:,0]+1.47,ey+pp[:,0],pp[:,1]],1),GR*(.22*on*g),.01,C,maxr=8)
gx=np.stack(np.meshgrid(np.arange(-7,8),np.arange(-10,11),np.arange(0,26)),-1).reshape(-1,3).astype(np.float32)
def same(B,t):
    g=win(t,35.0,39.35,.4,.4)
    if g<=0:return
    adv=lambda tt:(tt-35)*1.5+3.2*ss(38.6,39.4,tt);z=adv(t)
    C=cam((.5+.25*math.sin(t*.8),.5+.2*math.cos(t*.7),z%1-.6),(.5+.4*math.sin(t*.35),.5,z%1+7),.14*math.sin(t*.5));dz=adv(t)-adv(t-1/60)
    q=gx;q0=q+[0,0,dz]
    c1=math.exp(-max(t-36.95,0)*2)*(t>36.95);c2_=math.exp(-max(t-38.05,0)*2)*(t>38.05)
    ps=.035+.02*(c1+c2_);col=CY_*(.8+.9*c1)*(1-ss(37.9,38.1,t))+lerp(CY_,AM,c2_**.4)*(.8+.9*c2_)*ss(37.9,38.1,t)
    draw(B,q,col*(.85*g),ps,C,None,q0,near=.25,fog=(2,5.5),maxr=60);draw(B,q,col*(.10*g),ps*3.4,C,None,None,near=.4,fog=(2,5.),maxr=90)
trk=[]
_r=np.random.default_rng(21)
for i in range(17):
    k=[-1,1][i%3==0];spir=i%2==0;n=560 if spir else 420
    a=_r.random()*6.283;p=np.array([_r.uniform(-1.5,1.5),_r.uniform(-1.9,2.1),_r.uniform(-.8,.8)]);cur=_r.uniform(1.2,2.6)*k if spir else _r.uniform(.05,.5)*k;vz=_r.uniform(-.25,.25);pts=[]
    if not spir:p=p-2.2*np.array([math.cos(a),math.sin(a),0])
    for s in range(n):
        pts.append(p.copy());p=p+.0105*np.array([math.cos(a),math.sin(a),vz]);a+=.0105*cur*(1+(s/210.)**1.3 if spir else 1)
    pts=np.repeat(np.array(pts),4,0);j=_r.normal(size=pts.shape);trk.append((39.15+(0 if i<2 else (i-1)*.16),.55 if spir else .22,pts.astype(np.float32),j.astype(np.float32),AM*.25+WH*.8 if k<0 else CY_*.5+WH*.4))
FOG=(rng.random((9000,3))*2-1).astype(np.float32)*np.array([2.6,4,1.6],np.float32)
def cloud(B,t):
    g=win(t,39.0,43.9,.3,.6)
    if g<=0:return
    a=.35*math.sin((t-39)*.35)-.1;d=4.7-.35*(t-39);mk=lambda a,d:cam((d*math.sin(a),.5,-d*math.cos(a)),(0,0,0),.04*math.sin(t));C=mk(a,d)
    f=FOG.copy();f[:,1]=(f[:,1]-t*.12+4)%8-4;draw(B,f,np.array([.5,.65,.95])*(.13*g),.012,C,focus=4,coc=.07,maxr=14)
    for (t0,dur,p,j,c) in trk:
        if t<t0:continue
        n=len(p);h=(t-t0)/dur*1.0;s=np.arange(n)/n;m=s<h;age=np.clip((h-s[m])*dur,0,None)
        q=p[m]+j[m]*(.006+.020*np.minimum(age,3)**.7)[:,None]-np.array([0,.03,0])*age[:,None]
        draw(B,q,c*(.24*g*np.exp(-age*.4)+.8*g*np.exp(-age*14))[:,None],.0075,C,focus=d,coc=.05,maxr=9)
        if h<1: x,y,z,k=proj(p[int(h*(n-1))][None],C);glow(B,x[0],y[0],9,WH,1.4*g)
def s4(B,t): unseen(B,t);tube(B,t);same(B,t);cloud(B,t)
# ---------------- 5/6 field
fxg,fzg=np.meshgrid(np.linspace(-9,9,300),np.linspace(-3,17,270));FX=fxg.ravel().astype(np.float32);FZ=fzg.ravel().astype(np.float32);FX=FX+(np.repeat(np.arange(270),300)%2)*.03
PKT=[(-1.9,1.2,51.98),(1.8,.4,52.25),(.4,3.6,52.5),(-3.4,4.6,52.75),(3.6,3.9,53.0),(-1.2,7.0,53.25),(2.4,7.6,53.5),(-5.2,8.2,53.8),(5.4,8.4,54.0)]
def height(t):
    h=.05*np.sin(FX*1.3+t*1.1)*np.cos(FZ*1.1-t*.9)+.04*np.sin(FX*2.7-FZ*1.9+t*1.7);e=np.zeros_like(h)
    ps=[((-.2+.65*math.sin((t-45.4)*.7))*(1-ss(50,51.6,t)),1.6+0*t,45.75)]+PKT
    for i,(x,z,t0) in enumerate(ps):
        if t<t0:continue
        a=1-math.exp(-(t-t0)*4);a*=1+1.2*math.exp(-(t-t0)*5);r2=(FX-x)**2+(FZ-z)**2;r=np.sqrt(r2)
        w=np.exp(-r2/.55)*a*(1+(.5*ss(54.3,54.8,t) if 1 else 0));h=h+w*(.55*np.cos(r*7-t*8)+.35);e=e+w
        rr_=(t-t0)*3.2;ring=np.exp(-((r-rr_)/.22)**2)*math.exp(-(t-t0)*1.1);h=h+.22*ring;e=e+.35*ring
    return h,e
ST=sph(2600).astype(np.float32)*60;ST[:,1]=np.abs(ST[:,1])
def s5(B,t):
    g=win(t,43.2,59.3,.7,.9)
    if g<=0:return
    up=ss(46.8,50.5,t);u2=ss(50.6,52.6,t);
    def mk(tt): return cam((.7*math.sin(tt*.3)+1.8*math.sin((tt-51)*.22)*u2,.62+1.5*up+1.3*u2+.0,-3.2-1.1*up+ .25*(tt-43.3)*(1-up)*1.1-.6*u2),(0,.35-.25*up,1.7+1.2*u2),.05*math.sin(tt*.6),1300)
    C=mk(t);h,e=height(t);q=np.stack([FX,h,FZ],1)
    m=1-ss(58.2,59.2,t)
    if m<1:q=q+np.array([0,1,0],np.float32)*(1-m)*3*DS[:len(q)%42000].mean()
    e=np.minimum(e,1.6);hh=np.clip(h*1.6+.45,0,1)[:,None]
    col=(lerp(np.array([.10,.14,.55]),CY_*.9,hh)*.72+(WH*.55+CY_*.6)*(e**1.5)[:,None]*.95+VI*.35*(np.minimum(e,1)*(1-np.minimum(e,1)))[:,None])*g
    draw(B,q,col,.0085,C,focus=5.2,coc=.035,near=.25,maxr=10,fog=(4,7))
    draw(B,ST,WH*(1.3*g*ss(43.6,46,t))*(DS[:2600,None]**2+.1),.06,C,maxr=2.6)
# ---------------- 7 ending
S7=[(0,2),(63,2),(67.6,0)]
def tau(t): return t-70.4
SQ=[(-99,2),(67.7-70.4,0)]
def d7(t): return 3.6+3.2*(1-eo(58.4,60.4,t))
def s7orb(B,t,g):
    p=1+1.0*math.exp(-max(t-60.45,0)*2.2)*(t>60.45)+.05*math.sin(t*6)
    orbital_draw(B,tau(t),SQ,d7(t),g,pulse=p,prev=d7(t-1/60)); C=cam((0,0,-7.2),(0,0,0));dust(B,C,None,g)
LN=rng.random((3200,3))
def zoom7(t): return math.exp(math.log(38)*(1-ss(62.55,66.7,t)))
def s7(B,t):
    if t<62.7: s7orb(B,t,ss(58.4,59.4,t)*(1-ss(62.3,62.7,t)))
    if t>=62.3:
        g=ss(62.3,62.65,t);img=np.zeros((H,W,3),np.float32);s7orb(img,t,1.)
        if t<67.2:
            sm=cv2.resize(cv2.GaussianBlur(cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),1.6),(W,H))
            Z=zoom7(t);k=ss(1,9,Z);cx=lerp(CX,CX+30,k);cy=lerp(CY,CY-190,k)
            src=lerp(img,sm*1.25,ss(1.0,2.2,Z));src=f32(src)
            L.screen(P(B),P(src),W,H,F(Z),F(cx),F(cy),F(CX),F(CY),F(6.),F(1-ss(1.0,2.0,Z)),F(g))
            a=ss(4,12,Z)*g
            if a>0:
                cs=6*Z;ncol=int(W/cs)+3;ox=(CX-cx*Z)%cs-cs;n=min(len(LN),ncol*60)
                lane=np.floor(LN[:n,0]*ncol*3)/3*cs+ox;v=(500+900*LN[:n,2]);yy=(LN[:n,1]*2100+v*t)%2100-90
                dots(B,lane,yy-v/60,lane,yy,cl(.035*cs,1.5,5.5),(WH*1.5+CY_*.6)*(a*ss(3,16,Z)))
        else: B+=img
# ---------------- overlays
def font(c,s,f='Inter Display Black'):
    c.select_font_face(f);c.set_font_size(s)
def txt(c,s,x,y,size,col=(1,1,1),a=1.,f='Inter Display Black',align=.5,sh=.6,track=0):
    if a<=.01:return 0
    font(c,size,f);w=c.text_extents(s)[4]+track*len(s);x0=x-w*align
    c.new_path()
    if track:
        q=x0
        for ch in s:c.move_to(q,y);c.text_path(ch);q+=c.text_extents(ch)[4]+track
    else:c.move_to(x0,y);c.text_path(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgba(0,.01,.05,sh*a);c.set_line_width(size*.16);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill();return w
def power(c,base,exp,x,y,size,col,a):
    font(c,size);w=c.text_extents(base)[4];font(c,size*.56);w2=c.text_extents(exp)[4];font(c,size*.6);w3=c.text_extents(' m')[4]+size*.1;x0=x-(w+w2+w3)/2
    txt(c,base,x0,y,size,col,a,align=0);txt(c,exp,x0+w+4,y-size*.38,size*.56,col,a,align=0);txt(c,'m',x0+w+w2+size*.16,y,size*.6,col,a,align=0)
CC=(.36,.88,1.);AC=(1.,.74,.30);LB='Inter SemiBold'
def label(c,s,y,a,col=(.80,.87,1),size=38,tr=5): txt(c,s,540,y,size,col,a,LB,track=tr,sh=.5)
def caption(c,t):
    for a,e,ws in CAP:
        if a<=t<e:break
    else:return
    if t<1.75:return
    size=88;font(c,size);sp=30;ln=[[]];w=0
    for q in ws:
        k=c.text_extents(q[0])[4]
        if ln[-1] and w+k>880:ln.append([]);w=0
        ln[-1].append((q,k));w+=k+sp
    pop=eo(a,a+.16,t);y=1420-(len(ln)-1)*50
    for row in ln:
        x=540-(sum(k for _,k in row)+sp*(len(row)-1))/2
        for (s,b,f),k in row:
            on=ss(b-.05,b+.05,t);act=on*(1-ss(f+.02,f+.2,t));sc=(.88+.12*pop)*(1+.07*act)
            c.save();c.translate(x+k/2,y-30);c.scale(sc,sc)
            col=tuple(lerp(lerp(.62,1,on),v,act) for v in CC);txt(c,s,0,30,size,col,pop*(.55+.45*on),sh=.75);c.restore();x+=k+sp
        y+=104
def hud(c,t):
    # hook title
    if t<2.0:
        o=1-ss(1.65,1.95,t);z=1+.05*t
        c.save();c.translate(540,1400);c.scale(z,z);txt(c,'O ELÉTRON',0,-30,150,CC,o,sh=.7);k=.35+.65*ss(.8,1.0,t);txt(c,'EXISTE MESMO?',0,88,112,(1,1,1),o*k,sh=.7);c.restore()
    label(c,'A NUVEM DE PROBABILIDADE',300,win(t,2.3,6.2)*.9);label(c,'ONDE O ELÉTRON PODE ESTAR',352,win(t,2.5,6.2)*.9)
    # microscope
    a=win(t,7.0,12.6,.4,.4)
    if a>0:
        R=455;c.new_path();c.rectangle(0,0,W,H);c.arc_negative(CX,CY,R,2*math.pi,0);c.set_source_rgba(.005,.008,.02,.80*a);c.fill()
        c.set_line_width(5);c.set_source_rgba(.75,.85,1,.8*a);c.arc(CX,CY,R,0,7);c.stroke()
        for i in range(72):
            an=i*math.pi/36+t*.08;l=26 if i%6==0 else 12;c.set_line_width(3);c.move_to(CX+(R-8)*math.cos(an),CY+(R-8)*math.sin(an));c.line_to(CX+(R-8-l)*math.cos(an),CY+(R-8-l)*math.sin(an));c.set_source_rgba(.75,.85,1,.55*a);c.stroke()
        c.set_line_width(2);c.set_source_rgba(.75,.85,1,.35*a)
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):c.move_to(CX+dx*60,CY+dy*60);c.line_to(CX+dx*200,CY+dy*200);c.stroke()
        nm=h2(t)*.142*1.1
        lim=ss(10.55,10.8,t)
        label(c,'CAMPO DE VISÃO',222,a*.8,size=32);txt(c,(f'{nm:.1f}' if nm>=1 else f'{nm:.2f}').replace('.',',')+' nm',540,298,72,(1,1,1),a)
        label(c,'ÁTOMOS DE CARBONO',1290,win(t,8.6,10.4)*a,AC,34)
        bl=.6+.4*math.sin(t*14);label(c,'ELÉTRON: SÓ UM BORRÃO',1290,lim*a*bl,CC,38)
    # proton / dive
    a=win(t,13.5,16.5,.3,.4);label(c,'PRÓTON',262,a,AC,44,10)
    a=max(win(t,13.7,16.6,.3,.4),0)
    e=int(ex(t)+.02);a=win(t,13.7,20.65,.3,.3);k=ex(t)-e;pp=1+.18*math.exp(-k*9)*(e>15)
    if a>0:
        c.save();c.translate(540,372);c.scale(pp,pp);power(c,'10','−'+str(e),0,0,150 if t>16.6 else 96+54*ss(16.2,16.6,t),tuple(lerp(np.array(AC),np.array(CC),(ex(t)-15)/7)),a);c.restore()
    # earth
    a=win(t,20.95,23.95,.3,.25);label(c,'SE O PRÓTON FOSSE A TERRA…',212,a,size=40,tr=3)
    a=win(t,21.7,23.9,.3,.2)
    if a>0:
        x,y,z,k=proj(np.array([[.28,.42,-.86]],np.float32),cam((0,0,-4.35+.25*ss(20.5,24,t)),(0,0,0),.12));x,y=float(x[0]),float(y[0])
        c.set_source_rgba(*CC,a);c.set_line_width(4);c.arc(x,y,26,0,7);c.stroke();c.move_to(x+10,y-26);c.line_to(650,392);c.stroke()
        txt(c,'…o elétron teria',540,282,46,(1,1,1),a,LB);txt(c,'menos de 1,3 metro',540,364,78,CC,a)
    # tube
    a=win(t,30.55,33.2,.15,.6);z=1+.03*(t-30.5)
    if a>0:c.save();c.translate(540,400);c.scale(z,z);txt(c,'1897',0,0,230,AC,a*.95,sh=.3);c.restore()
    label(c,'TUBO DE RAIOS CATÓDICOS',1215,win(t,31.2,35.1)*.95,size=36)
    label(c,'CAMPO ELÉTRICO LIGADO: O FEIXE ENTORTA',300,win(t,33.2,35.15)*.95,CC,33,2)
    def tag(k,v,u,a,col):
        if a>0:label(c,k,262,a,col,44,12);txt(c,v,540,372,82,(1,1,1),a);txt(c,u,540,430,40,(.8,.87,1),a,LB)
    tag('CARGA','−1,602 × 10⁻¹⁹','coulomb',win(t,36.9,38.0,.12,.12),CC);tag('MASSA','9,109 × 10⁻³¹','quilograma',win(t,38.0,39.2,.12,.25),AC)
    label(c,'CADA RISCO = UMA PARTÍCULA QUE PASSOU',300,win(t,40.2,43.3)*.95,size=33,tr=2)
    label(c,'O CAMPO DO ELÉTRON',290,win(t,46.0,50.4)*.95,CC,42,8)
    label(c,'UM SÓ CAMPO',290,win(t,54.5,58.1)*.95,CC,42,8)
    
    a=win(t,62.8,65.6)
    for (x0,y0,w0,h0,k0) in((170,215,740,150,a),(80,1322,920,140,win(t,62.45,66.7,.2,.5))):
        if k0<=0:continue
        c.new_path();r=40
        for ax,ay,s0 in((x0+w0-r,y0+r,-.5),(x0+w0-r,y0+h0-r,0),(x0+r,y0+h0-r,.5),(x0+r,y0+r,1)):c.arc(ax,ay,r,s0*math.pi,(s0+.5)*math.pi)
        c.close_path();c.set_source_rgba(0,.01,.05,.72*k0);c.fill()
    if a>0:
        label(c,'PIXELS DE UMA TELA, DE PERTO',278,a,size=34,tr=2);label(c,'PONTOS CLAROS = ELÉTRONS',334,a,CC,34,2)
FL=[(6.95,.15),(29.4,.45),(39.1,.10),(45.8,.10),(60.45,.12),(19.3,.18),(24.8,.2)]
SH=[(6.95,10),(19.3,16),(29.4,30),(24.8,10),(30.6,12),(45.8,10),(36.95,8),(38.05,8),(60.45,12)]+[(p[2],5) for p in PKT]
noise=rng.integers(0,256,(256,256)).astype(np.uint8)
neb=np.zeros((300,220),np.float32)
for s,m in((60,1),(28,.55),(12,.25)):
    q=cv2.GaussianBlur(rng.normal(size=neb.shape).astype(np.float32),(0,0),s);neb+=q/q.std()*m
neb=np.clip((neb-neb.min())/(neb.max()-neb.min()),0,1)**2
def bgd(t):
    dark=1-.92*win(t,23.9,27.4,.8,.6);x=20+18*math.sin(t*.05);y=40+t*1.2
    M=np.float32([[W/180,0,-x*W/180],[0,H/180*.62,-y*H/180*.62*.35]]);n=cv2.warpAffine(neb,M,(W//4*4,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    warm=win(t,12.3,17,.6,.6)+win(t,6.9,12.6)*.5
    c=lerp(np.array([.035,.045,.15]),np.array([.13,.045,.06]),warm);o=n[...,None]*(c*dark).astype(np.float32)+np.float32([.006,.008,.022])*dark
    return f32(o)
def frame(t):
    B=np.zeros((H,W,3),np.float32)
    if t<7.15:s1(B,t)
    if 6.6<t<12.8:s2(B,t)
    if 12.3<t<27.8:s3(B,t)
    if 26.5<t<44:s4(B,t)
    if 43.1<t<59.4:s5(B,t)
    if t>58.3:s7(B,t)
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.45+cv2.GaussianBlur(q,(0,0),7)*.35+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.45
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=bgd(t)
    fl=sum(a*math.exp(-(t-s)*9) for s,a in FL if 0<=t-s<1);k=sum(a*math.exp(-(t-s)*7) for s,a in SH if 0<=t-s<1)
    out=np.zeros((H,W,4),np.uint8);L.finish(P(B),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud(c,t);caption(c,t);s.flush();return out
def enc(a,b,name):
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -threads 1 -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 seg/{name}.tmp.mp4'.split(),stdin=subprocess.PIPE)
    o=np.empty((H,W,3),np.uint8)
    for i in range(a,b):L.rgb24(P(frame(i/FPS)),W*H,P(o));p.stdin.write(o.tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(f'seg/{name}.tmp.mp4',f'seg/{name}.mp4')
if __name__=='__main__':
    if sys.argv[1]=='s':
        import time;T=[float(x) for x in sys.argv[3:]];ims=[];tt=[]
        for x in T:
            z=time.time();o=frame(x)[...,:3];tt.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        n=6
        while len(ims)%n:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]));print(tt)
    else:
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,2112),f'{i:02d}')
