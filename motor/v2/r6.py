# Video 6: E se voce caisse num buraco negro? Uso: python3 r6.py s <png> <tempos> | r <trechos>
import sys
from r3 import *
import r,t6
r.CAP=t6.CAP;END=t6.END;NF=t6.NF
# ---------- buraco negro com raios de luz reais (bn.c)
BN=ctypes.CDLL('./bn.so');Z6=np.random.default_rng(66)
def _ruido(h,w,o,s=(1,1)):
    a=np.zeros((h,w),np.float32);k=1.
    for i in range(o):
        n=Z6.random((max(2,int(h/s[0]/2**(o-1-i))),max(2,int(w/s[1]/2**(o-1-i))))).astype(np.float32);n=np.concatenate([n,n[:,:2]],1)
        m=cv2.resize(n,(int(w*n.shape[1]/(n.shape[1]-2))+1,h),interpolation=cv2.INTER_CUBIC)[:,:w];a+=m*k;k*=.6
    q=np.abs(np.linspace(-1,1,w,dtype=np.float32));q=q*q*(3-2*q);a=(a*(1-q)+np.roll(a,w//2,1)*q)/np.sqrt((1-q)**2+q**2)+a.mean()*(1-1/np.sqrt((1-q)**2+q**2));a-=a.min();return a/a.max()
def _ceu(sw=6144,sh=3072):
    y,x=np.mgrid[0:sh//4,0:sw//4].astype(np.float32);la=(y/(sh//4)-.5)*np.pi;lo=x/(sw//4)*2*np.pi
    n=_ruido(sh//4,sw//4,6,(6,6));n2=_ruido(sh//4,sw//4,7,(4,4));w=la-.55*np.sin(lo+.6)-.16*(n-.5)
    b=np.exp(-(w/.20)**2);dust=np.clip(1-1.5*np.exp(-((w+.02)/.07)**2)*n2*1.3,0,1)
    m=(b*(.25+1.1*n2**2)*dust)[...,None]*np.float32([.42,.30,.62])+(b**3*n**2*dust)[...,None]*np.float32([.65,.30,.25])+((np.clip(n-.45,0,1)**2)*np.clip(1.25-np.abs(la),0,1))[...,None]*np.float32([.05,.12,.28])
    S=cv2.resize(m.astype(np.float32),(sw,sh),interpolation=cv2.INTER_LINEAR)*.42
    N=26000;v=sph(N);k=np.abs(v[:,1]-.0)<2;yy=np.arccos(v[:,1])/np.pi*sh;xx=(np.arctan2(v[:,2],v[:,0])/(2*np.pi)%1)*sw
    mg=(Z6.random(N)**9*3.2+.14);cc=np.where((Z6.random(N)<.3)[:,None],[1.,.72,.5],[.78,.88,1.])*mg[:,None]
    L.splat(P(S),sw,sh,N,*[P(f32(a)) for a in(xx,yy,xx,yy,.75+.9*np.minimum(mg,1.6),cc)]);return f32(S)
CEU=_ceu()
DTX=_ruido(256,2048,5,(2,14))*.65+_ruido(256,2048,4,(1.2,60))*.55;DTX=f32(np.clip((DTX-DTX.mean())/DTX.std()*.22+.5,0,1.2))
PALA=f32([[.75,.05,.16],[1.05,.36,.12],[1.1,.92,.80]]);PALB=f32([[.10,.10,.75],[.15,.55,1.05],[.85,1.,1.1]])
def bh(B,pos,tgt,g=1.,t=0.,roll=0.,f=1400.,fall=0,dg=1.,sg=1.,rin=3.,rout=9.5,pal=None,cy=None,cx=None):
    if g<=0:return
    C=cam(pos,tgt,roll,f);BN.trace(P(B),W,H,F(f),F(CX if cx is None else cx),F(CY if cy is None else cy),P(f32(C[1])),P(f32(C[0])),fall,P(CEU),CEU.shape[1],CEU.shape[0],F(sg),F(dg*1.5),F(rin),F(rout),P(DTX),DTX.shape[1],DTX.shape[0],F(t),P(PALA if pal is None else pal),F(g))
# ---------- astronauta (altura 2, de frente para -z)
_a=[((0,.80,0),(0,.82,0),.27,.27),((0,.42,0),(0,.02,0),.25,.23),((0,.46,.27),(0,.08,.27),.20,.19)]
for s in(-1,1):_a+=chain([(s*.25,.42,0),(s*.52,.20,-.06),(s*.70,.42,-.22)],[.125,.11,.10])+chain([(s*.13,-.08,0),(s*.21,-.50,-.12),(s*.23,-.90,.06),(s*.25,-1.0,-.08)],[.165,.14,.12,.11])
ASQ,ASN=cached('../buraco/astro',lambda:surface(_a,22000,20.))
VIS=(ASQ[:,1]>.66)&(ASQ[:,2]<-.12)&(np.abs(ASQ[:,0])<.21)&(ASQ[:,1]<.98);JIT=Z6.normal(size=(22000,3)).astype(np.float32);RN=Z6.random(22000).astype(np.float32)
SUIT=np.array([.86,.90,1.])
def rotZ(q,a):c,s=math.cos(a),math.sin(a);return q@np.array([[c,s,0],[-s,c,0],[0,0,1]],np.float32)
def astro(B,x,y,px,t,g=1.,col=SUIT,rot=0.,yaw=0.,pit=0.,li=(-.4,.7,-.4),lc=None,rim=.75,sy=1.,sx=1.,occ=1.,scat=0.,warp=None):
    """x,y centro na tela; px altura em pixels"""
    k=px/280.;C=cam((0,0,-10),(0,0,0),0,1400);q=ASQ*[sx,sy,sx];n=ASN
    q=rotX(rotY(q.astype(np.float32),yaw),pit);n=rotX(rotY(n,yaw),pit);sh=shade(q*k,n,C,rim,li);c=np.where(VIS[:,None],np.array([1.,.62,.20])*.55*(.25+sh[:,None]*1.5),col*sh[:,None])
    if lc is not None:l2=np.clip(n@(np.array(li)/np.linalg.norm(li)),0,1);c=c+np.array(lc)*(l2**2*.7*(n[:,2]<.25))[:,None]
    q=rotZ(q,rot)*k+np.array([(x-CX)/140,(CY-y)/140,0],np.float32)
    if scat>0:q=q+JIT*scat*np.array([1,1,.1],np.float32)
    if warp is not None:q=warp(q)
    sz=max(.0125*k,.008)*(1+.5*(sy>1.3))
    if occ>0:
        M=np.zeros((H,W,3),np.float32);draw(M,q,np.ones(3)*.8,sz*1.25,C,maxr=9);m=np.minimum(M[...,:1],1)*occ*min(g,1);B*=1-m
    draw(B,q.astype(np.float32),c*(.33*g*min(1,(300/px)**.35 if px>300 else 1)),sz,C,maxr=8)
def orb(D,el,az=0.):return(D*math.cos(el)*math.sin(az),D*math.sin(el),-D*math.cos(el)*math.cos(az))
O3=(0,0,0)
# ---------- A gancho
def sA6(B,t,g):
    k=ss(-1,6.7,t);D=lerp(25,13.5,k);bh(B,orb(D,.13+.05*k,.02*t),O3,g*1.1,t,.42-.10*k,cy=650)
    f=cl((t+.8)/7.4);e=f**1.6;x=lerp(250,505,e);y=lerp(1085,760,e);px=lerp(330,46,e**.8);astro(B,x,y,px,t,g,rot=-.35+.22*t,yaw=.4+.12*t,li=(.5,.8,-.1),lc=(1.,.45,.18))
# ---------- B visto de longe: mais lento, mais vermelho, mais apagado
def pB(t):e=1-math.exp(-max(t-6.4,0)*.62);return lerp(215,520,e),lerp(330,690,e),e
def sB6(B,t):
    g=win(t,6.35,13.0,.5,.45)
    if g<=0:return
    bh(B,orb(11.5,.10,.5+.02*t),O3,g*.62,t*.6,-.30,cy=930,cx=600)
    red=ss(8.6,10.6,t);dim=1-.97*ss(10.2,12.2,t);col=lerp(SUIT,np.array([1.,.10,.04]),red);x,y,e=pB(t);w=.30*math.exp(-(t-6.4)*.45)
    for i in range(9):   # frentes de luz: cada vez mais espacadas e mais vermelhas
        te=6.6+.34*(1.42**i-1)/.42;a=t-te
        if 0<a<3.2:
            xe,ye,_=pB(te);R=a*330;q=RG;cc=lerp(np.array([.55,.8,1.]),np.array([1.,.12,.05]),ss(8.0,10.4,te));px,py=xe+q[:,0]*R,ye+q[:,1]*R;dots(B,px,py,px,py,2.0,np.tile(cc*(.34*g*(1-a/3.2)**1.6*(1-.7*ss(9.5,12,te))),(len(q),1)))
    for j in(3,2,1):
        x0,y0,_=pB(t-.32*j)
        if t-.32*j>6.45 and math.hypot(x-x0,y-y0)>9:astro(B,x0,y0,300,t,g*dim*.16,col,rot=-.5+.12*pB(t-.32*j)[2]*4,yaw=.5,occ=0)
    astro(B,x,y,300,t,g*dim*1.1,col,rot=-.5+.48*e,yaw=.5,li=(.5,-.7,-.3),occ=dim)
# ---------- C visto por voce
def sC6(B,t):
    g=win(t,12.65,16.25,.4,.4)
    if g<=0:return
    k=cl((t-12.6)/3.7);D=lerp(11,3.3,k**1.25);p=orb(D,.30-.10*k,.9);bh(B,p,(0,.35*(1-k),0),g*.85,t,.22*math.sin(t*.8),f=820,fall=1,dg=.75)
# ---------- D pequeno
def sD6(B,t):
    g=win(t,16.0,20.75,.4,.4)
    if g>0:
        bh(B,orb(17-2.2*ss(16,20.7,t),.16,-.6),O3,g,t*1.6,-.38,cy=800,pal=PALB)
        e=cl((t-16.1)/2.9);x=lerp(905,735,e);y=lerp(455,545,e**1.3);sc=ss(18.7,19.4,t)
        if sc<1:astro(B,x,y,150,t,g*(1-sc),rot=.5,yaw=-.4,li=(-.4,-.8,-.2),lc=(.2,.6,1.),sy=1+1.3*ss(18.0,19.2,t),sx=1-.4*ss(18.,19.2,t),occ=1-sc)
        if t>18.8:  # fragmentos espiralam para dentro
            n=5200;u=np.clip((t-18.8-.5*RN[:n])/1.5,0,1);a0=math.atan2(-255,195);R0=321;ra=R0*(1-.72*u**1.4)+JIT[:n,0]*13;an=a0-u**1.5*2.7+JIT[:n,1]*.05;px=CX+ra*np.cos(an);py=800+ra*np.sin(an);px0=CX+(ra+3)*np.cos(an+.05*u);py0=800+(ra+3)*np.sin(an+.05*u);dots(B,px0,py0,px,py,1.6,np.array([.55,.85,1.])*(.7*g*(u>0)*(1-u)**.7)[:,None])
    g=win(t,20.4,28.75,.4,.5)
    if g>0:
        bh(B,orb(13,.2,.4),O3,g*.62,t*1.6,0.,cy=1640,pal=PALB);k=ss(21.6,24.6,t);z=ss(24.3,25.9,t);sy=1+.75*k+2.0*z;sx=1-.38*k-.52*z
        def warp(q):
            y=(CY-q[:,1]*140);u=np.clip((y-560)/950,0,1.5);w=1-.93*np.clip(z*(.35+1.1*u),0,1);q=q.copy();q[:,1]-=(z*np.clip(u,0,2)**1.5*5.2+.8*k*np.clip(u,0,2)**1.3);q[:,0]=q[:,0]*w+.05*z*np.sin(q[:,1]*2.2+t*7);return q
        astro(B,540,640+40*z,400,t,g*(1-.35*z),yaw=.25*math.sin(t*.7),li=(-.5,.6,-.5),lc=(.10,.35,.9),sy=sy,sx=sx,warp=warp,occ=1)
        if z>0: # fio que escorre
            n=7000;u=(np.arange(n)*.618+t*.55)%1;y=430+u**1.35*1170;x=540+7*np.sin(y*.0157+t*7)+JIT[:n,0]*(16*(1-u)+2.5);dots(B,x,y-10-22*u,x,y,1.5,np.array([.6,.85,1.])*(.33*g*z*np.sin(np.pi*np.clip(u*1.05,0,1))**.5)[:,None])
        a=win(t,21.4,24.7,.3,.4)*g   # setas: forca nos pes e na cabeca
        if a>0:
            for x,y0,ln,cc in((250,1000,310,np.array([1.,.20,.25])),(830,1000,310,np.array([1.,.20,.25])),(250,420,85,np.array([.45,.8,1.])),(830,420,85,np.array([.45,.8,1.]))):
                l=ln*(eo(21.5,22.2,t) if y0>900 else eo(23.0,23.6,t));s=np.linspace(0,1,150)
                if l>2:
                    dots(B,x+0*s,y0+s*l,x+0*s,y0+s*l,5.,cc*(.40*a*(.3+.7*((s*3-t*2)%1)))[:,None])
                    for sg_ in(-1,1):dots(B,x+sg_*s*34,y0+l-s*38,x+sg_*s*34,y0+l-s*38,5.,np.tile(cc*.5*a,(150,1)))
# ---------- E galaxia -> gigante -> cruzar
_n=70000;_r=np.concatenate([np.abs(Z6.normal(size=16000))*.42,.35+3.3*Z6.random(_n-16000)**.75]);_ar=(Z6.integers(0,4,_n)*np.pi/2);_an=_ar+2.15*np.log(_r+.25)+Z6.normal(size=_n)*(.20+.12*(Z6.random(_n)<.3)*5);_an[:16000]=Z6.random(16000)*6.283
GQ=np.stack([_r*np.cos(_an),Z6.normal(size=_n)*np.where(_r<.8,.16*np.exp(-_r),.03),_r*np.sin(_an)],1).astype(np.float32);_p=Z6.random(_n)
GC=np.where((_r<.75)[:,None],[1.,.70,.42],np.where((_p<.09)[:,None],[1.,.25,.5],[.45,.62,1.]))*(.35+1.2*Z6.random(_n)**4)[:,None]*np.exp(-_r*.22)[:,None]
def sE6(B,t):
    g=win(t,28.45,32.0,.45,.6)
    if g>0:
        z=ss(30.4,31.9,t);D=lerp(7.2-.35*(t-28.5),.10,z**.8);C=cam(orb(D,.80-.25*z,.1),O3,.35,1250);sky(B,C,g*.6,t);q=rotY(GQ,-.09*t);draw(B,q,GC*(.30*g),.0105,C,maxr=7,near=.03);x,y,_,_=at(C,O3);glow(B,x,y,34,np.array([1.,.75,.5]),.5*g)
    g=win(t,31.4,34.95,.6,.4)
    if g>0:bh(B,orb(lerp(34,12.5,ss(31.2,35,t)**.8),.15,1.7),O3,g*1.05,t*.5,.25)
    g=win(t,34.55,38.35,.4,.4)
    if g>0:
        k=t-35.65;D=float(np.interp(t,[34.5,35.65,38.4],[2.3,1.,.42]));p=orb(D,.32,2.4);bh(B,p,O3,g*.9,t*.5,.12*math.sin(t*.5)+.2,f=640,fall=1,dg=.42);fl=math.exp(-((t-35.65)/.16)**2)
        R=np.interp(t,[34.6,35.65,36.5],[120,560,1500]);px,py=CX+RG[:,0]*R,CY+RG[:,1]*R;dots(B,px,py,px,py,3.,np.tile(np.array([.4,.85,1.])*(.55*g*(1-ss(36,36.4,t))),(len(RG),1)))
        astro(B,540+10*math.sin(t*.9),800+12*math.sin(t*1.3),330,t,g,rot=.16*math.sin(t*.8),yaw=3.14+.25*math.sin(t*.6),li=(-.3,.8,.5),lc=(.8,.55,.6),rim=1.2)
# ---------- F nem a luz volta: raios em queda (coordenadas de Painleve-Gullstrand)
def fundo(B,t,g,a=0.):
    draw(B,rotY(SKQ,a),np.where((SKM>.6)[:,None],[1.,.75,.6],[.62,.66,1.])*(SKM*g*2.6*(.8+.2*np.sin(t*3+SKM*999)))[:,None],.05,cam((0,0,0),(0,0,1),0,1100),maxr=2.4)
SKQ=(sph(5200)*60).astype(np.float32);SKM=(Z6.random(5200)**7*1.5+.10)
def raios(r0,n):
    th=np.linspace(0,2*np.pi,n,endpoint=False)+.03;r=np.full(n,r0);ph=np.full(n,-np.pi/2);pr=np.cos(th);Lz=r0*np.sin(th);out=[]
    for i in range(520):
        out.append(np.stack([r*np.cos(ph),r*np.sin(ph)],1))
        for _ in range(4):
            h=.0025;e=np.sqrt(pr**2+(Lz/r)**2)+1e-9;ok=r>.03;dr=pr/e-r**-.5;dp=Lz/r**2/e;dq=Lz**2/r**3/e-.5*pr*r**-1.5
            r=np.where(ok,np.maximum(r+h*dr,.03),r);ph=np.where(ok,ph+h*dp,ph);pr=np.where(ok,pr+h*dq,pr)
    return np.array(out,np.float32)
RF=raios(1.75,64);RD=raios(.86,64)
def sF6(B,t):
    g=win(t,38.0,41.1,.4,.4)
    if g<=0:return
    fundo(B,t,g*.8,.05*t);S_=300;u=(np.arange(9000)*.618+t*.35)%1;a=np.arange(9000)*2.399+1.5*u;R=60+950*(1-u);x=CX+R*np.cos(a);y=CY+R*np.sin(a);x0=CX+(R+20)*np.cos(a-.03);y0=CY+(R+20)*np.sin(a-.03);dots(B,x0,y0,x,y,1.4,np.array([.42,.30,.95])*(.42*g*np.sin(np.pi*u))[:,None])
    rg=RG*S_;dots(B,CX+rg[:,0],CY+rg[:,1],CX+rg[:,0],CY+rg[:,1],3.2,np.tile(np.array([1.,.25,.35])*.65*g,(len(rg),1)));glow(B,CX,CY,12,WH,.8*g)
    for P_,t0,cc,sp in((RF,38.15,np.array([.45,.85,1.]),230),(RD,39.25,np.array([1.,.72,.30]),52)):
        if t>t0:
            m=int(min((t-t0)*sp,519));i0=max(0,m-90);q=P_[i0:m+1];s=(np.arange(len(q))/max(len(q)-1,1))[:,None]*np.ones((1,64));X=CX+q[...,0]*S_;Y=CY-q[...,1]*S_*-1;c=cc*(.55*g*(s**1.5))[...,None]
            dots(B,X.ravel(),Y.ravel(),X.ravel(),Y.ravel(),2.3,c.reshape(-1,3));dots(B,X[-1],Y[-1],X[-1],Y[-1],4.5,np.tile(cc*1.2*g,(64,1)))
# ---------- G o centro vira o futuro: para qualquer lado, amanha
AM_=textpts([('AMANHÃ',CY+75,212)],16000);AMQ=np.stack([(AM_[:,0]-CX)/200,(CY-AM_[:,1])/200,0*AM_[:,0]],1).astype(np.float32)
def face():
    q=[]
    for i in range(60):
        l=.30 if i%5==0 else .13;s=np.linspace(0,1,26 if i%5==0 else 9);a=i*np.pi/30;q.append(np.stack([(2.6-l*s)*np.sin(a),(2.6-l*s)*np.cos(a),0*s],1))
    return np.concatenate(q+[RG[::2]*2.75]).astype(np.float32)
FCQ=face()
def sG6(B,t):
    g=win(t,40.75,48.5,.4,.45)
    if g<=0:return
    yaw=1.5708*(eo(45.25,46.0,t)+eo(46.35,47.1,t));yw0=1.5708*(eo(45.25,46.0,t-1/60)+eo(46.35,47.1,t-1/60));mk=lambda a:cam(O3,(math.sin(a),0,math.cos(a)),0,1000);C,C0=mk(yaw),mk(yw0)
    dr=ss(43.7,44.2,t);fundo(B,t,g*.9,-yaw)
    for d in range(3):
        if d==0 and t>46.2:continue
        if d>0 and t<45.1:continue
        for i in range(9):
            z=((i*2.6-(t-40)*2.3)%23.4)+.5;f=min(1,(z-.5)/1.5)*math.exp(-z/9);a=(t*(.5+.13*i))%6.283;h=np.linspace(0,2.0,50);q=np.concatenate([FCQ,np.stack([h*math.sin(a),h*math.cos(a),0*h],1).astype(np.float32),np.stack([h*.62*math.sin(a/12+i),h*.62*math.cos(a/12+i),0*h],1).astype(np.float32)])+np.array([0,0,z],np.float32)
            draw(B,rotY(q,d*1.5708),lerp(VI*.9+.1,np.array([1.,.45,.25]),i/9)*(.55*g*f),.013,C,C0,maxr=7)
        z=lerp(9.5,6.2,ss(43.6,45.2,t)) if d==0 else lerp(7.5,5.6,ss(45.2,46.4,t)) if d==1 else lerp(7.,4.9,ss(46.4,48.4,t));b=(dr if d==0 else 1)
        q=AMQ+JIT[:16000]*(.6*(1-b))+np.array([0,0,z],np.float32);draw(B,rotY(q.astype(np.float32),d*1.5708),np.array([1.,.80,.42])*(.36*g*b),.016,C,C0,maxr=6)
    p=.04*math.sin(t*2);lean=(ss(45.2,45.6,t)-ss(45.8,46.2,t)+ss(46.3,46.7,t)-ss(46.9,47.3,t));astro(B,540,1105+10*math.sin(t*1.5),230,t,g,rot=p-.35*lean,yaw=3.14+.5*lean,li=(0,.8,.6),lc=(1.,.6,.3))
# ---------- H o centro: ninguem sabe
QM=textpts([('?',1010,640)],22000);EQP=textpts([('Gμν = 8πG Tμν / c⁴',CY,96)],22000);HA_=Z6.random(22000)*6.283;HR=Z6.random(22000)
def sH6(B,t):
    g=win(t,48.2,54.45,.45,.4)
    if g<=0:return
    fundo(B,t,g*.7,.04*t);u=(np.arange(26000)*.618+t*.30)%1;R=12+980*(1-u)**1.6;a=np.arange(26000)*2.399+7.*u**2+t*.3;fl=.42+.3*np.sin(np.arange(26000)*.01);x=CX+R*np.cos(a);y=CY+R*np.sin(a)*.75;da=.045+.05*u;x0=CX+R*1.03*np.cos(a-da);y0=CY+R*1.03*np.sin(a-da)*.75;v=1-.62*ss(49.9,50.4,t)
    dots(B,x0,y0,x,y,1.4,lerp(np.array([.45,.12,.75]),np.array([1.,.55,.35]),(u**2)[:,None])*(.30*g*v*np.sin(np.pi*np.clip(u,0,1))**.6)[:,None]);glow(B,CX,CY,15,WH,.9*g*(1-ss(49.8,50.2,t)))
    k=np.clip((t-49.75-HR*.25)/.45,0,1);k=1-(1-k)**3;o=ss(51.3,52.0,t);b=np.clip((t-53.25-HR*.25)/.9,0,1)
    if t>49.7:
        tx=lerp(CX+(QM[:,0]-CX)*k,EQP[:,0],o);ty=lerp(CY+(QM[:,1]-CY)*k,EQP[:,1],o);sw=math.sin(math.pi*o)*90;tx=tx+np.cos(HA_)*(sw*HR+b*(80+600*HR));ty=ty+np.sin(HA_)*(sw*HR+b*(80+600*HR))+b*b*120
        j=1.2+5*ss(52.6,53.3,t);tx=tx+j*np.sin(t*23+HA_*9)*.6;ty=ty+j*np.cos(t*19+HA_*7)*.6
        dots(B,tx,ty,tx,ty,1.6,lerp(lerp(np.array([.55,.85,1.]),np.array([1.,.85,.6]),o),np.array([1.,.2,.2]),ss(52.8,53.4,t))*(lerp(.30,.19,o)*g*(1-b)*(k>0))[:,None])
# ---------- I cronometro
def sI6(B,t):
    g=win(t,54.2,59.75,.4,.4)
    if g<=0:return
    bh(B,orb(30-1.*(t-54),.13,3.),O3,g*.42,t*.5,.3);B*=1-.55*g;k=ss(55.2,58.5,t)*60;R=375
    for i in range(60):
        a=i*math.pi/30;on=cl(k-i);ln=46 if i%5==0 else 26;s=np.linspace(0,1,16);x=CX+(R-ln*s)*math.sin(a);y=CY-(R-ln*s)*math.cos(a);fr_=math.exp(-abs(k-i)*.5);c=lerp(np.array([.25,.28,.45]),np.array([.45,.88,1.]),on)*(.35+.65*on)+WH*fr_*.6*(k<59.5);dots(B,x,y,x,y,4.2,np.tile(c*(.55*g),(16,1)))
    a=k*math.pi/30;s=np.linspace(.0,1,90);x=CX+(R+34-s*18)*math.sin(a);y=CY-(R+34-s*18)*math.cos(a);glow(B,x[0],y[0],9,WH,1.2*g)
# ---------- J ultimos segundos
def sJ6(B,t):
    g=win(t,59.4,64.55,.4,.32)
    if g<=0:return
    D=math.exp(np.interp(t,[59.4,62,64.5],[math.log(.95),math.log(.30),math.log(.012)]));k=ss(60.2,63.4,t);p=np.array(orb(D,.32,2.4+.05*t));n=-p/np.linalg.norm(p);u=np.array([0,1,0.]);up=u-n*(n@u);up/=np.linalg.norm(up);a=k*1.45
    bh(B,p,p+n*math.cos(a)+up*math.sin(a),g*(.95+.5*k),t*.5,.35*math.sin((t-59)*.5),f=700,fall=1,dg=.42,sg=1.2);w=ss(63.2,64.4,t)
    x=540;y=1010;astro(B,x,y,lerp(300,250,k),t,g*(1-.4*w),rot=.2*math.sin(t*.7)-.2,yaw=3.14+.3*math.sin(t*.5),li=(-.2,.9,.4),lc=(.75,.75,1.),sy=1+1.1*w,sx=1-.3*w)
# ---------- K aqui fora: a Terra
def _terra():
    from scipy.spatial import cKDTree
    sh,sw=700,1400;y,x=np.mgrid[0:sh,0:sw];la=np.pi/2-(y+.5)/sh*np.pi;lo=(x+.5)/sw*2*np.pi;q=np.stack([np.cos(la)*np.cos(lo),np.sin(la),np.cos(la)*np.sin(lo)],-1).reshape(-1,3)
    d,i=cKDTree(EQ).query(q,k=4);w=1/(d+1e-3);l=((EL[i]*w).sum(1)/w.sum(1)).reshape(sh,sw).astype(np.float32);l=np.clip((cv2.GaussianBlur(l,(0,0),1.2)-.5)*5+.5,0,1);n=_ruido(sh,sw,6,(5,5));c=_ruido(sh,sw,7,(3,7));c=np.clip((c-.555)*4.6,0,1)
    ab=np.abs(la)[...,None];des=np.exp(-((ab-.42)/.16)**2);land=lerp(np.float32([.10,.26,.09]),np.float32([.50,.38,.20]),np.clip(des*1.1*(.5+n[...,None]),0,1));ice=np.clip((ab-1.12)*7,0,1);land=lerp(land,np.float32([.9,.95,1.]),ice)
    day=lerp(np.float32([.012,.055,.17])*np.ones_like(land),land,l[...,None]);day=lerp(day,np.float32([.95,.97,1.]),c[...,None]*.85);cit=(Z6.random((sh,sw))**60*l*(np.abs(la)<1.05)*np.clip(n*2.4-.9,0,1)).astype(np.float32);cit=cv2.GaussianBlur(cit,(0,0),1.)*3.
    return f32(np.concatenate([day,cit[...,None]*(1-c[...,None]*.6)],2))
TER=_terra()
def earth6(B,t,g,cx,cy,R):
    m=int(R*1.35);x0=max(0,int(cx-m));x1=min(W,int(cx+m));y0=max(0,int(cy-m));y1=min(H,int(cy+m));y,x=np.mgrid[y0:y1,x0:x1].astype(np.float32);X=(x-cx)/R;Y=(cy-y)/R;r2=X*X+Y*Y;rr_=np.sqrt(r2);Zz=np.sqrt(np.clip(1-r2,0,1));ins=np.clip((1-rr_)*R,0,1)[...,None]
    s=np.array([math.cos(.62-.05*(t-65)),.42,-.30+.05*(t-65)]);s/=np.linalg.norm(s);n=np.stack([X,Y,-Zz],-1);li=n@s
    ti=.30;yy=Y*math.cos(ti)+X*math.sin(ti);xx=X*math.cos(ti)-Y*math.sin(ti);lo=(np.arctan2(-Zz,xx)+3.2+.05*t)%(2*np.pi);la=np.arccos(np.clip(yy,-1,1));T=cv2.remap(TER,(lo/(2*np.pi)*1399).astype(np.float32),(la/np.pi*699).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    d=np.clip(li*1.25+.10,0,1)[...,None]**.9;fz=(1-Zz)[...,None];c=T[...,:3]*d*1.25+np.float32([1.,.62,.25])*T[...,3:]*np.clip(-li*4+.1,0,1)[...,None]*.8+np.float32([.16,.42,1.])*(fz**2.6*np.clip(li+.32,0,1)[...,None]*1.3)+np.float32([1.,.36,.12])*(np.exp(-((li-.03)/.10)**2)[...,None]*fz*.35)
    n2=np.stack([X/np.maximum(rr_,1e-3),Y/np.maximum(rr_,1e-3)],-1)@s[:2];hal=np.exp(-np.maximum(rr_-1,0)/.045)[...,None]*np.float32([.18,.48,1.])*np.clip(n2+.35,0,1.2)[...,None]*.75
    S_=B[y0:y1,x0:x1];S_[:]=S_*(1-ins)+(c*ins+hal*(1-ins)*(rr_>=.995)[...,None])*g
def sK6(B,t,g):
    if g<=0:return
    k=ss(64.6,71.4,t);C=cam(O3,(.12*k,.03,1),0,1300);draw(B,SKQ,np.where((SKM>.6)[:,None],[1.,.85,.7],[.75,.86,1.])*(SKM*g*2.6*(.8+.2*np.sin(t*3+SKM*999)))[:,None],.05,C,maxr=2.4)
    earth6(B,t,g,560+10*k,650,lerp(385,425,k));astro(B,lerp(245,285,k),1085-14*math.sin(t*.8),255,t,g,rot=.16+.05*math.sin(t*.7),yaw=2.7,li=(.8,.5,.1),lc=(.75,.85,1.),rim=1.)
# ---------- textos
RC=(1.,.36,.36);BC=(.50,.86,1.);OC_=(1.,.62,.30)
def hud6(c,t):
    if t<2.75:
        o=1-ss(2.45,2.75,t);z=1+.02*t;c.save();c.translate(540,1360);c.scale(z,z);txt(c,'E SE VOCÊ CAÍSSE',0,-60,98,(1,1,1),o);txt(c,'NUM BURACO',0,58,124,OC_,o*(.4+.6*ss(1.3,1.45,t)));txt(c,'NEGRO?',0,186,140,OC_,o*(.4+.6*ss(1.75,1.9,t)));c.restore()
    def tag(k,v,a,col=OC_,sz=66,x0=150,w0=780):
        if a>0:panel(c,x0,185,w0,205,a);label(c,k,248,a,col,36,4);txt(c,v,540,348,sz,(1,1,1),a)
    a=win(t,6.7,12.4);label(c,'VISTO DE LONGE',235,a,BC,46,8)
    a=win(t,13.0,16.0);label(c,'VISTO POR VOCÊ',235,a,OC_,46,8)
    tag('BURACO NEGRO PEQUENO','10 VEZES A MASSA DO SOL',win(t,16.4,20.5),BC,52)
    a=win(t,19.0,20.5,.25,.3)
    if a>0:
        for i in range(48):
            an=i*math.pi/24;c.set_source_rgba(*RC,a*.9);c.set_line_width(5);c.arc(540,800,345,an,an+.075);c.stroke()
        txt(c,'O FIM VEM ANTES',540,1225,56,RC,a)
    a=win(t,26.95,28.6,.12,.35)
    if a>0:k=eo(27.0,28.2,t);c.save();c.translate(540,330);c.scale(1-.10*k,1+1.0*k);txt(c,'ESPAGUETIFICAÇÃO',0,0,96,BC,a);c.restore()
    tag('SAGITÁRIO A*','4 MILHÕES DE SÓIS',win(t,31.7,34.7),OC_,70)
    tag('FRONTEIRA CRUZADA','NADA DE ESPECIAL',win(t,35.8,38.0,.2,.3),BC,68)
    a=win(t,38.3,40.95);label(c,'FRONTEIRA',CY-335,a,(1,.45,.5),34,6)
    txt(c,'DE FORA, A LUZ ESCAPA',540,300,50,BC,win(t,38.25,39.2,.2,.2));txt(c,'DE DENTRO, NUNCA',540,300,60,OC_,win(t,39.3,40.95,.2,.3))
    a=win(t,54.5,59.6)
    if a>0:
        k=int(ss(55.2,58.5,t)*60+.001);e=ss(58.45,58.6,t);label(c,'TEMPO ATÉ O CENTRO',285,a,OC_,42,5);txt(c,f'{k//60}:{k%60:02d}',540,CY+50 if e<1 else CY+25,190,(1,1,1),a);z=1+.15*(1-eo(58.45,58.8,t));c.save();c.translate(540,CY+110);c.scale(z,z);txt(c,'NO MÁXIMO',0,0,48,BC,a*e);c.restore()
    a=win(t,59.8,64.35,.3,.12)
    if a>0:label(c,'TEMPO DESTE VÍDEO',255,a,OC_,40,5);k=int(t);txt(c,f'{k//60}:{k%60:02d}',540,400,150,(1,1,1) if t<63.9 else RC,a)
    a=win(t,65.0,70.5,.5,.5)
    if a>0:k=int(t);txt(c,f'{k//60}:{k%60:02d}',540,170,74,(.85,.92,1),a*.85)
r.FL=[(18.9,.05),(35.65,.06),(58.5,.04)];r.SH=[(18.9,7),(25.4,7),(53.4,8),(58.5,7),(63.9,8)]
def frame6(t):
    B=np.zeros((H,W,3),np.float32)
    if t<6.9:sA6(B,t,1-ss(6.4,6.85,t))
    for a,b,f in((6.3,13.1,sB6),(12.6,16.3,sC6),(15.9,28.8,sD6),(28.4,38.4,sE6),(37.9,41.2,sF6),(40.7,48.6,sG6),(48.1,54.5,sH6),(54.1,59.8,sI6),(59.3,64.6,sJ6)):
        if a<t<b:f(B,t)
    if t>64.5:
        e=ss(END-.75,END-.05,t);sK6(B,t,ss(64.55,65.3,t)*(1-e))
        if e>0:A=np.zeros_like(B);sA6(A,t-END,e);B+=A
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.30+cv2.GaussianBlur(q,(0,0),7)*.20+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.22
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=np.empty((H,W,3),np.float32);bg[:]=(.004,.004,.010)
    fl=sum(a*math.exp(-(t-s)*9) for s,a in r.FL if 0<=t-s<1);k=sum(a*math.exp(-(t-s)*7) for s,a in r.SH if 0<=t-s<1)
    out=np.zeros((H,W,4),np.uint8);r.L.finish(P(f32(B)),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud6(c,t);r.caption(c,t);s.flush();return out
if __name__=='__main__':
    r.frame=frame6
    if sys.argv[1]=='s':
        import time;ims=[];tm=[]
        for x in map(float,sys.argv[3:]):z=time.time();o=frame6(x)[...,:3];tm.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        while len(ims)%7:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]));print(max(tm),sum(tm)/len(tm))
    else:
        os.makedirs('../buraco/seg',exist_ok=True)
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../buraco/seg/{i:02d}')
        print('done')
