import sys
from r2 import *
import r,t3
r.CAP=[c for c in t3.CAP if c[0]>2.9];END=63.0;NF=1890
G_=np.random.default_rng(12);GOLD=np.array([1.,.74,.34]);WARM=np.array([1.,.86,.62]);NIGHT=np.array([.16,.26,.75])
def c3(name,f):return cached('../natal/'+name,f)
# ---------- models
camel=chain([(-.60,1.22,0),(-.05,1.34,0),(.48,1.26,0)],[.29,.33,.27])+[((-.08,1.58,0),(-.06,1.80,0),.23,.10)]+chain([(.48,1.22,0),(.88,1.12,0),(1.10,1.50,0),(1.17,1.92,0)],[.21,.15,.115,.10])+[((1.17,1.96,0),(1.50,1.86,0),.115,.075),((1.10,2.06,.05),(1.07,2.15,.06),.03,.02),((-.86,1.30,0),(-.95,.80,0),.035,.03)]
rider=[((-.06,1.72,0),(-.05,2.30,0),.27,.15),((-.03,2.56,0),(-.02,2.62,0),.12,.12),((-.05,2.25,.14),(.36,2.02,.06),.075,.05),((-.05,2.25,-.14),(.36,2.02,-.06),.075,.05),((-.05,1.75,.20),(.12,1.30,.30),.12,.07),((-.10,2.60,0),(-.18,2.20,0),.12,.13)]
leg=chain([(0,0,0),(.05,-.55,0),(0,-1.08,0),(.08,-1.12,0)],[.125,.07,.05,.055])
KQ,KN=c3('camel',lambda:surface(camel,17000,18.));RQ,RN=c3('rider',lambda:surface(rider,9000,20.));LQ,LN_=c3('leg',lambda:surface(leg,2200,22.))
def camelpts(ph,t):
    w=t*3.0+ph;q=[KQ+np.array([0,.035*math.sin(w*2),0],np.float32),RQ+np.array([.02*math.sin(w),.045*math.sin(w*2+.3),0],np.float32)];n=[KN,RN];col=[np.tile(GOLD*.55+PK*.10,(len(KQ),1)),None]
    for i,(x,z) in enumerate(((-.50,-.15),(-.50,.15),(.42,-.15),(.42,.15))):
        a=.30*math.sin(w+[0,math.pi,math.pi*.5,math.pi*1.5][i]);c,s=math.cos(a),math.sin(a);R=np.array([[c,s,0],[-s,c,0],[0,0,1]],np.float32);q.append(LQ@R+np.array([x,1.13,z],np.float32));n.append(LN_@R)
    return q,n
RC=[CY_*.75+WH*.1,PK*.85+VI*.2,GOLD]
def crown(k):
    a=np.linspace(0,2*np.pi,240);y=2.70+.05*np.abs(((a*8/(2*np.pi))%1)*2-1);return np.stack([-.02+.125*np.cos(a),y,.125*np.sin(a)],1).astype(np.float32)
CRW=crown(0)
def caravan(B,C,t,g,x0=0.,sd=1):
    for i,(dx,dz) in enumerate(((0,0),(-2.75,.35),(-5.4,-.15))):
        q,n=camelpts(i*2.1,t);o=np.array([x0+dx,0,dz],np.float32);cc=(C[0],C[1]-o,C[2])
        for j,(a,b) in enumerate(zip(q,n)):
            col=RC[i] if j==1 else GOLD*.50+np.array([.10,.05,.05]);draw(B,a+o,col*(shade(a,b,cc,1.05,(.4,.9,-.25))*.62*g)[:,None],.0078,C,maxr=7,near=.2)
        draw(B,CRW+o+[0,.045*math.sin((t*3+i*2.1)*2+.3),0],WARM*(1.0*g),.012,C,maxr=7)
_x,_z=np.meshgrid(np.linspace(-16,16,330),np.linspace(-4.5,26,230));DX=_x.ravel().astype(np.float32);DZ=(_z.ravel()+(np.arange(330*230)%2)*.05).astype(np.float32)
def dh(x,z):f=np.clip(np.abs(z)/3-.25,0,1)**1.5;return (f*(.42*np.sin(.42*x+.55*z+1)+.30*np.sin(.9*x-.35*z)+.5*np.clip(z/14,0,1)*np.sin(.25*x+2))).astype(np.float32)-.02
def dunes(B,C,g,off=0.,sx=0.,col=NIGHT,hl=WARM):
    X=DX+sx*0;h=dh(X+off,DZ);e=.05;nx=(h-dh(X+off+e,DZ))/e;nz=(h-dh(X+off,DZ+e))/e;l=np.clip(.35+.9*nx*.4-.9*nz*.7,0,1);rip=.75+.25*np.sin((X+off)*9+DZ*3+h*22)
    draw(B,np.stack([X+sx,h,DZ],1),(col*.42*(.4+l[:,None])+hl*(l[:,None]**2.5)*.34)*(rip*g)[:,None],.0105,C,near=.4,maxr=6,fog=(9,9))
SKY=sph(2600).astype(np.float32);SKY[:,1]=np.abs(SKY[:,1])*1.0+.02;SMAG=(G_.random(2600)**5+.10).astype(np.float32);SCOL=np.where((G_.random(2600)<.25)[:,None],WARM,WH*.85+CY_*.15)
def sky(B,C,g,t=0.):draw(B,SKY*70+[C[1][0],0,C[1][2]],SCOL*(SMAG*1.6*g*(.75+.25*np.sin(t*4+SMAG*900)))[:,None],.06,C,maxr=2.4)
RT=np.linspace(0,1,200)**1.35
def star(B,x,y,s,g,t=0.,col=WARM):
    tw=1+.08*math.sin(t*7)+.05*math.sin(t*17);glow(B,x,y,s*.34*tw,col*.7+.35,1.9*g)
    for a,l,m in((0,5.2,.95),(math.pi,5.2,.95),(math.pi/2,9.5,1.1),(-math.pi/2,6.5,1.1),(math.pi/4,2.6,.5),(-math.pi/4,2.6,.5),(3*math.pi/4,2.6,.5),(-3*math.pi/4,2.6,.5)):
        d=RT*l*s*tw;c=(col*.75+.3)*(m*g*(1-RT)**1.8)[:,None];px=x+d*math.cos(a);py=y+d*math.sin(a);dots(B,px,py,px,py,np.maximum(s*.085*(1-RT)**1.3,.9),c)
def at(C,p):x,y,z,k=proj(np.array([p],np.float32),C);return float(x[0]),float(y[0]),float(z[0]),float(k[0])
def beam(B,x,y,x2,y2,g,w=60):
    n=2600;k=G_.random(n);s=G_.normal(size=n)*w*(.15+k);px=x+(x2-x)*k+s;py=y+(y2-y)*k;dots(B,px,py,px,py+7,1.5,WARM*(.30*g*(1-k*.55)*np.exp(-(s/(w*(.15+k)))**2))[:,None])
# Bethlehem
def town(seed,n):
    R=np.random.default_rng(seed);q=[];c=[]
    for i in range(n):
        x=R.uniform(-3.4,3.4);z=R.uniform(-.8,1.6);w=R.uniform(.35,.7);h=R.uniform(.4,1.0)*(1.25-abs(x)/5);p=box(x-w/2,x+w/2,-.3,h,z-w/2,z+w/2,1500);q.append(p);c.append(np.tile(NIGHT*.34+GOLD*.10,(1500,1)))
        if R.random()<.45:v=sph(700);v[:,1]=np.abs(v[:,1]);q.append(v*[w*.42,w*.42,w*.42]+[x,h,z]);c.append(np.tile(NIGHT*.42+GOLD*.13,(700,1)))
        for k in range(R.integers(1,4)):
            wx=x+R.uniform(-.3,.3)*w;wy=R.uniform(.1,max(h-.15,.15));p=R.random((130,3))*[.06,.10,.0]+[wx,wy,z-w/2-.01];q.append(p);c.append(np.tile(GOLD*1.5,(130,1)))
    return np.concatenate(q).astype(np.float32),np.concatenate(c)
TQ,TC=town(4,20)
# ---------- A hook
def camA3(u):a=-.10+.035*u;return cam((9.7*math.sin(a)-2.15,.85+.02*u,-9.7*math.cos(a)),(-2.15,2.45,0),.0,1150)
def sA3(B,u,g,t):
    C=camA3(u);sky(B,C,g,u);dunes(B,C,g,off=u*.42);caravan(B,C,u,g);star(B,CX+8*math.sin(u*.3),400,66*(1+.10*ss(0,3,u)),g,u)
# ---------- B travel + Bethlehem
def sB3(B,t):
    g=win(t,2.85,7.55,.5,.5)
    if g<=0:return
    k=ss(3,7.4,t);C=cam((-9.5+2.2*k,2.0+1.7*k,-6.2+1.2*k),(3.6*k-1.2,1.6+.3*k,3.5+3*k),0,1150);sky(B,C,g,t);dunes(B,C,g,off=t*.42)
    caravan(B,C,t,g,x0=-2.2+.55*(t-3));o=np.array([5.2,.5,11.5]);draw(B,TQ*1.25+o,TC*(.30*g),.014,C,maxr=6)
    x,y,z,_=at(C,o+[0,8.6,0]);x2,y2,_,_=at(C,o+[0,.5,0]);y=max(y,330);star(B,x,y,52,g,t);beam(B,x,y,x2,y2,g*ss(4.2,5.4,t),50)
# telescope observer
obs=[((0,1.62,0),(.02,1.68,0),.115,.12),((0,1.42,0),(0,1.52,0),.06,.06),((0,1.35,-.17),(0,1.35,.17),.075,.075),((0,1.3,0),(0,.90,0),.16,.15)]
for z in(-.09,.09):obs+=chain([(0,.9,z),(.02,.47,z*1.3),(-.03,.05,z*1.5),(.12,.02,z*1.5)],[.11,.08,.055,.05])
obsA=obs+chain([(0,1.35,.2),(.22,1.20,.2),(.38,1.48,.08)],[.065,.055,.05])+chain([(0,1.35,-.2),(.2,1.15,-.2),(.36,1.42,-.06)],[.065,.055,.05])
tel=[((.12,1.55,0),(1.05,2.25,0),.055,.10)]+[((.55,1.83,0),(.55+dx,.02,dz),.025,.02) for dx,dz in((.35,.25),(.35,-.25),(-.28,0))]
OQa,ONa=c3('obsA',lambda:surface(obsA,15000,20.));TEQ,TEN=c3('tele',lambda:surface(tel,9000,30.))
obsP=obs+chain([(0,1.35,-.2),(.05,1.10,-.27),(.03,.85,-.25)],[.065,.055,.05])+chain([(0,1.36,.2),(.30,1.52,.17),(.58,1.72,.14)],[.065,.055,.045])
OQp,ONp=c3('obsP',lambda:surface(obsP,17000,20.))
TA=G_.random(900)*6.283;TR=50+1350*np.sqrt(G_.random(900));TM=G_.random(900)**3+.12;TCc=np.where((G_.random(900)<.3)[:,None],WARM,WH*.7+CY_*.4)
def sTr(B,t):
    g=win(t,7.0,11.95,.5,.5)
    if g<=0:return
    rot=.35*(t-7)+.55*(t-7)**1.6*.3;L=.06+.75*ss(7.1,9.6,t);px,py=560,620;m=46
    k=np.linspace(0,1,m);a=TA[:,None]+rot-L*k[None];x=px+TR[:,None]*np.cos(a);y=py+TR[:,None]*np.sin(a);x1=px+TR[:,None]*np.cos(a-L/m);y1=py+TR[:,None]*np.sin(a-L/m)
    v=(TM[:,None]*(1-k[None])**1.3)*g*.55;ok=(y<1350);c=(TCc[:,None,:]*v[...,None]);dots(B,x1[ok],y1[ok],x[ok],y[ok],1.35,c[ok])
    C=cam((.9*math.sin(.1*(t-7)),.75,-5.6),(.35,1.72,0),0,1300);dunes(B,C,g);
    for q,n,cc in((OQa,ONa,CY_*.75),(TEQ,TEN,GOLD)):draw(B,q,cc*(shade(q,n,C,1.1,(.3,.9,-.2))*.62*g)[:,None],.0075,C,maxr=6)
# ---------- C comet
CT_=G_.random(34000);CJ=G_.normal(size=(34000,2));CK=G_.random(34000)<.36
def pagoda():
    q=[];c=[]
    for i in range(5):
        w=1.15-.17*i;y=.82*i;q.append(box(-w*.36,w*.36,y,y+.52,-w*.36,w*.36,1500));c.append(np.tile(np.array([.55,.12,.10])*.7+NIGHT*.1,(1500,1)))
        n=3600;s=G_.random(n);a=G_.random(n)*4;f=a.astype(int);u=(a-f)*2-1;hw=w*(.34+.42*s);cu=(np.abs(u)**4)*.16*s;yy=y+.82-.30*s+.10*s*s+cu;px=np.where(f%2==0,u*hw,np.where(f==1,hw,-hw));pz=np.where(f%2==0,np.where(f==0,hw,-hw),u*hw);q.append(np.stack([px,yy,pz],1));e=(s>.93)
        c.append(np.where(e[:,None],GOLD*1.25,NIGHT*.35+GOLD*.16))
        p=G_.random((260,3))*[w*.3,.26,0]+[-w*.15,y+.12,-w*.36-.01];q.append(p);c.append(np.tile(GOLD*1.3,(260,1)))
    h=G_.random(500);q.append(np.stack([.02*np.cos(h*99),4.05+h*.6,.02*np.sin(h*99)],1));c.append(np.tile(GOLD,(500,1)));return np.concatenate(q).astype(np.float32),np.concatenate(c)
PGQ,PGC=pagoda()
def comet(B,x,y,s,g,t):
    k=CT_**1.5;a1=-2.52;d=k*s*11;w=CJ[:,0]*s*(.10+.95*k);bend=k*k*s*3.2
    dirx,diry=-math.cos(a1),math.sin(a1);nx,ny=-diry,dirx
    px=np.where(CK,x+dirx*d*1.15+nx*CJ[:,0]*s*(.07+.22*k),x+dirx*d+nx*(w+bend));py=np.where(CK,y+diry*d*1.15+ny*CJ[:,0]*s*(.07+.22*k),y+diry*d+ny*(w+bend))
    fl=.7+.3*np.sin(CT_*60-t*9+CJ[:,1]);v=(1-k)**1.5*g*fl;c=np.where(CK[:,None],CY_*.6+VI*.15,WARM*.62)*(v*.42)[:,None];dots(B,px-dirx*6,py-diry*6,px,py,1.7,c);glow(B,x,y,s*.40,WARM*.6+.45,2.0*g)
def sC(B,t):
    g=win(t,11.5,20.75,.5,.55)
    if g<=0:return
    a=.05*(t-16);C=cam((8.4*math.sin(a),1.2,-8.4*math.cos(a)),(0,3.1,0),0,1150);sky(B,C,g,t);dunes(B,C,g*.8);draw(B,(PGQ*[1.15,1,1.15]+[1.3,0,.6]).astype(np.float32),PGC*(.75*g),.0105,C,maxr=6)
    k=(t-11.5)/9.2;e=eo(11.6,12.8,t);comet(B,lerp(120,400,k)-(1-e)*500+30,lerp(900,640,k)+(1-e)*330,lerp(62,82,k),g*e,t)
# ---------- D conjunction
PSn=30000;_i=np.arange(PSn)+.5;_y=1-2*_i/PSn;_a=_i*2.399963;_r=np.sqrt(1-_y*_y);SP=np.stack([_r*np.cos(_a),_y,_r*np.sin(_a)],1).astype(np.float32)
def jcol(q,t):
    y=q[:,1];lo=np.arctan2(q[:,2],q[:,0]);w=y+.018*np.sin(lo*9+y*30)+.012*np.sin(lo*17-y*50);b=.5+.5*np.sin(w*21+.6)*np.cos(w*8);c=lerp(np.array([.62,.36,.20]),np.array([1.,.86,.66]),b[:,None]);s=np.exp(-(((lo+1.35)/.27)**2+((y+.36)/.11)**2));return lerp(c,np.array([.95,.30,.14]),s[:,None])
def vcol(q):
    y=q[:,1];lo=np.arctan2(q[:,2],q[:,0]);w=np.sin(5*y+2.6*np.abs(y)+1.5*np.cos(lo)+.8*np.sin(lo*3+y*6))*.5+.5;w2=np.sin(lo*2-np.abs(y)*9+2*np.sin(y*4+lo))*.5+.5;return lerp(np.array([.72,.45,.20]),np.array([1.,.93,.74]),(w*.55+w2*.45)[:,None])
JC=jcol(SP,0);VC=vcol(SP)
def planet(B,C,cen,R,col,spin,g,L=(.75,.35,-.55),size=.0085,tilt=.1):
    q=rotX(rotY(SP,spin),tilt);l=np.array(L);l/=np.linalg.norm(l);v=C[1]-np.array(cen);v/=np.linalg.norm(v);f=q@v;li=np.clip(q@l,0,1)**.8;vis=f>-.02;c=col*((.03+.95*li)*g*np.clip(f*2+.6,0,1))[:,None]+np.array([.4,.55,1.])*(.10*g*(1-np.clip(f,0,1))**4*(li+.1))[:,None]
    draw(B,(q[vis]*R+np.array(cen)).astype(np.float32),c[vis]*.40,size*max(R,.12)*1.15,C,maxr=9)
def sD3(B,t):
    g=win(t,20.4,29.9,.5,.5)
    if g<=0:return
    C=cam((0,0,-6),(0,0,0),0,1300);sky(B,C,g*.8,t);C2=cam((0,1.1,-7),(0,3.35,0),0,1150);dunes(B,C2,g*.8)
    k=ss(24.2,28.05,t);far=ss(23.0,27.9,t);R=lerp(.95,.02,far**.8);e=eo(20.5,21.8,t);s=lerp(1.18,.0,k)
    pj=(-s-(1-e)*3,.55+.12*(1-k)+.45*k,0);pv=(s+(1-e)*3,.55-.55*(1-k)+.45*k,0)
    if R>.05:planet(B,C,pj,R*1.0,JC,t*.35,g*(1-ss(.8,1,far)),size=.0095);planet(B,C,pv,R*.66,VC,-t*.2,g*(1-ss(.8,1,far)),size=.0095)
    m=ss(.45,1,far)*g;x,y,_,_=at(C,pj);x2,y2,_,_=at(C,pv);mg=ss(27.6,28.1,t)
    if m>0:star(B,x,y,26*(1-mg)+4,m*(1-mg*.5),t,GOLD);star(B,x2,y2,34*(1-mg)+4,m*(1-mg*.5),t+1,WH*.9)
    if mg>0:star(B,(x+x2)/2,(y+y2)/2,70*mg*(1+.5*math.exp(-(t-28.05)**2*20)),g*mg,t)
# ---------- E Venus
RY=G_.random((5200,3))
def sE(B,t):
    g=win(t,29.4,40.2,.5,.6)
    if g<=0:return
    z=eo(29.5,33.4,t);d=lerp(26,3.55,z)-.25*ss(33,39,t);C=cam((0,0,-d),(0,0,0),0,1300);sky(B,C,g*.7,t);L=(.72,.22,-.62)
    if z<.95:x,y,_,_=at(C,(0,0,0));star(B,x,y,60*(1-z)+6,g*(1-ss(.55,.95,z)),t)
    planet(B,C,(0,0,0),1.,VC,t*.22+.5,g*ss(.2,.6,z)*.95,L,size=.0105,tilt=-.15)
    n=6000;h=sph(n)*(1.02+.05*G_.random((n,1)));f=np.clip(h@(np.array(L)/np.linalg.norm(L)),0,1)*np.exp(-(h[:,2]/.5)**2);draw(B,h,WARM*(.30*g*z*f)[:,None],.012,C,maxr=7)
    s=ss(36.5,37.6,t)*g
    if s>0: # sunlight arriving from the right, reflected to the viewer
        k=(RY[:,0]+t*.55)%1;l=np.array(L)/np.linalg.norm(L);p=sph(5200);p=p*np.sign((p@l))[:,None];kk=k[:,None]
        inn=p*1.02+l*(1-kk*2)*3.4;ref=2*(p@l)[:,None]*p-l;ref[:,2]-=.8;out=p*1.02+ref*(kk*2-1)*2.6;q=np.where(kk<.5,inn,out);b=np.where(k<.5,1.,1-(k*2-1));q0=np.where(kk<.5,q+l*.09,q-ref*.07);draw(B,q,np.where(kk<.5,GOLD,WARM)*(.50*s*b)[:,None],.008,C,None,q0,near=.4,maxr=5)
# ---------- F nativity
kneel=lambda s:[((0,1.18,0),(.03,1.22,0),.125,.13),((0,1.24,0),(-.10,.95,0),.155,.17),((-.02,.98,0),(-.08,.55,0),.17,.22),((-.08,.5,0),(-.10,.12,0),.24,.33),((-.1,.12,0),(-.5,.08,0),.2,.12),((.0,.86,.15),(.30,.70,.06),.07,.05),((.0,.86,-.15),(.30,.70,-.06),.07,.05)]
MQ,MN=c3('kneel',lambda:surface(kneel(1),17000,16.))
def stable():
    q=[];S=lambda a,b,n,w=.05:q.append(np.array(a)+(np.array(b)-np.array(a))*G_.random((n,1))+G_.normal(size=(n,3))*w*.5)
    for x in(-1.75,1.75):
        for z in(-.6,.9):S((x,0,z),(x,1.75,z),900)
    for z in(-.6,.9):S((-2.15,1.62,z),(0,2.75,z),1300);S((2.15,1.62,z),(0,2.75,z),1300);S((-1.75,1.75,z),(1.75,1.75,z),900)
    for i in range(15):
        k=i/14
        for s in(-1,1):S((s*2.15*(1-k),1.64+1.11*k,-.75),(s*2.15*(1-k),1.64+1.11*k,1.05),240,.03)
    return np.concatenate(q).astype(np.float32)
SBQ=stable()
def manger():
    q=[]
    for z in(-.22,.22):
        for a,b in(((-.34,.05,z),(.26,.55,z)),((.34,.05,z),(-.26,.55,z))):q.append(np.array(a)+(np.array(b)-np.array(a))*G_.random((500,1))+G_.normal(size=(500,3))*.012)
    p=G_.random((3200,3));p=np.stack([(p[:,0]-.5)*.72,.50+.10*p[:,1]+.16*np.abs(p[:,0]-.5)*2,(p[:,2]-.5)*.5],1);return np.concatenate(q).astype(np.float32),p.astype(np.float32)
MGQ,HAY=manger();BB,BBn=c3('baby',lambda:surface([((-.16,.66,0),(.10,.66,0),.085,.095),((.21,.70,0),(.22,.70,0),.075,.075)],5000,22.))
SPA=G_.random(1500)*6.283;SPR=G_.random(1500)
def sF(B,t):
    g=win(t,39.5,47.7,.7,.6)
    if g<=0:return
    a=.22*math.sin((t-43.5)*.18);d=7.3-1.1*ss(39.6,46.5,t);C=cam((d*math.sin(a),1.15,-d*math.cos(a)),(0,2.0,0),0,1250);sky(B,C,g*.8,t);dunes(B,C,g*.7)
    dl=np.linalg.norm(SBQ-[0,.7,0],axis=1);draw(B,SBQ,(GOLD*.55*np.exp(-dl/1.5)[:,None]+NIGHT*.22)*g,.010,C,maxr=6)
    for sx,col in((-1,CY_*.62+WH*.05),(1,GOLD*.55+PK*.22)):
        q=MQ*np.array([-sx,1.,1.],np.float32)*(1 if sx<0 else 1.10)+np.array([sx*.92,0,0],np.float32);n=MN*np.array([-sx,1,1],np.float32);draw(B,q,col*(shade(q,n,C,.75,(-sx*.95,-.05,-.25))*.62*g)[:,None],.0078,C,maxr=6)
    draw(B,MGQ,GOLD*(.45*g),.010,C,maxr=6);draw(B,HAY,GOLD*(.34*g),.009,C,maxr=6);p=1+.12*math.sin(t*2.2);draw(B,BB,WARM*(.55*g*p),.010,C,maxr=6);x,y,_,_=at(C,(.02,.72,0));glow(B,x,y,34*p,WARM,.75*g)
    n=1500;k=(G_.random(n)*0+np.arange(n)*.618+t*.10)%1;an=SPA;rr_=.25+1.4*k*SPR;draw(B,np.stack([rr_*np.cos(an),.6+1.6*k,rr_*np.sin(an)*.6],1),WARM*(.5*g*np.sin(np.pi*k))[:,None],.008,C,maxr=5)
    e=ss(43.8,45.0,t);x,y,_,_=at(C,(0,4.35,0));star(B,x,y,46+22*e,g*(.8+.35*e),t);x2,y2,_,_=at(C,(0,.8,0));beam(B,x,y,x2,y2,g*(.5+.6*e),70)
# ---------- G caravan from behind
def sG(B,t):
    g=win(t,47.0,50.6,.6,.7)
    if g<=0:return
    k=ss(47,50.4,t);C=cam((-12.5+1.2*k,1.5+.4*k,-2.4),(4,2.7+.2*k,1.6),0,1250);sky(B,C,g,t);dunes(B,C,g,off=t*.42);caravan(B,C,t,g,x0=-1.8+.5*(t-47));star(B,CX,450,54,g,t)
# ---------- H dawn at the sea
_sx,_sz=np.meshgrid(np.linspace(-15,15,360),np.linspace(1.5,40,230)**1.0);SX=_sx.ravel().astype(np.float32);SZ=(_sz.ravel()).astype(np.float32)
def sH(B,t):
    g=win(t,49.8,62.2,.8,1.1)*(1-.55*ss(59.6,60.3,t))
    if g<=0:return
    C=cam((0,1.25,-5.2),(0,2.35,4),0,1150);dw=.35+.65*ss(50,60,t);hz=at(C,(0,1.25,500))[1];yy=np.arange(H,dtype=np.float32);u=np.clip((hz-yy)/900,-.05,1)
    gr=(np.array([1.,.40,.13])*np.exp(-np.maximum(u,0)/.085)[:,None]*.75+np.array([.70,.20,.42])*np.exp(-np.maximum(u,0)/.24)[:,None]*.36+np.array([.10,.17,.55])*np.exp(-np.maximum(u,0)/.7)[:,None]*.30)*(dw*g);gr[yy>hz]*=np.exp(-(yy[yy>hz]-hz)/60)[:,None]*.55
    xs=np.exp(-((np.arange(W)-CX)/760.)**2).astype(np.float32);B+=(gr[:,None,:]*xs[None,:,None]).astype(np.float32);sky(B,C,g*(1-.45*dw),t)
    vx,vy=CX+40,455-10*math.sin(t*.2);f=1+.55*math.exp(-max(t-58.75,0)*1.2)*(t>58.75)+.25*ss(51,52,t);star(B,vx,vy,44*f,g,t,WH*.95)
    h=.10*np.sin(SX*1.1+t*1.2+SZ*.5)+.07*np.sin(SZ*2.1-t*1.7+SX*.4)+.04*np.sin(SX*3.3-t*2+SZ*2.7);x,y,z,_=proj(np.stack([SX,h,SZ],1),C);rf=np.exp(-((x-vx)/(26+(y-hz)*.16))**2);gl=np.clip(np.sin(SZ*7-t*4+SX*5)*.5+.5,0,1)**3
    col=NIGHT*.26*(.5+4*np.clip(h,0,1))[:,None]+np.array([1.,.42,.2])*(np.exp(-(SZ-1.5)*-.02)*0+.16*dw*np.clip(h*5+.4,0,1)*np.clip(SZ/22,0,1))[:,None]+WH*(rf*(.25+1.3*gl)*.8)[:,None];draw(B,np.stack([SX,h,SZ],1),col*g,.016,C,maxr=5,near=.5)
    q=OQp@np.array([[.35,0,-.94],[0,1,0],[.94,0,.35]],np.float32);n=ONp@np.array([[.35,0,-.94],[0,1,0],[.94,0,.35]],np.float32);q=q*1.0+np.array([-.95,-.0,-.9],np.float32);draw(B,q,(CY_*.40+GOLD*.35)*(shade(q,n,C,1.0,(.3,.5,.9))*.6*g)[:,None],.0072,C,maxr=6)
    s=np.stack([v.ravel() for v in np.meshgrid(np.linspace(-6,6,150),np.linspace(-3,1.7,46))],1);draw(B,np.stack([s[:,0],.03*np.sin(s[:,0]*2+s[:,1]*3)-.04,s[:,1]],1),(GOLD*.14+NIGHT*.12)*g,.011,C,maxr=5)
# ---------- I particle text
def textpts(lines,n):
    s=cairo.ImageSurface(cairo.FORMAT_A8,W,H);c=cairo.Context(s);c.select_font_face('Inter Display Black')
    for tx,y,sz in lines:c.set_font_size(sz);e=c.text_extents(tx);c.move_to(CX-e[2]/2-e[0],y);c.show_text(tx)
    s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(H,-1)[:,:W];y,x=np.nonzero(a>128);i=G_.integers(0,len(x),n);return np.stack([x[i]+G_.random(n)-.5,y[i]+G_.random(n)-.5],1)
FT=textpts([('FELIZ',880,250),('NATAL',1105,250)],52000);FA=G_.random(52000)*6.283;FR=G_.random(52000);FS=G_.random(52000)
def sI(B,t):
    g=ss(59.7,60.3,t)*(1-ss(62.1,62.9,t))
    if g<=0:return
    k=np.clip((t-59.75-FS*.45)/.75,0,1);k=1-(1-k)**3;o=np.clip((t-61.9-FS*.25)/.8,0,1)**2;sp=(1-k)*(300+700*FR)+o*(200+500*FR);x=FT[:,0]+np.cos(FA+k*2)*sp+1.2*np.sin(t*5+FA*3);y=FT[:,1]+np.sin(FA+k*2)*sp+1.2*np.cos(t*4+FA*5)-o*200
    c=lerp(WARM,GOLD,(FT[:,1:2]-650)/480)*((.13+.30*np.sin(t*6+FA*4)**8+.07*k)*g)[:,None];dots(B,x,y,x,y,1.7,c)
# ---------- overlays
def hud3(c,t):
    if t<2.85:
        o=1-ss(2.55,2.8,t);z=1+.03*t;c.save();c.translate(540,1395);c.scale(z,z);txt(c,'E SE A ESTRELA DE BELÉM',0,-118,70,(1,1,1),o);txt(c,'NÃO FOSSE',0,10,112,(1,1,1),o*(.35+.65*ss(1.3,1.45,t)));txt(c,'UMA ESTRELA?',0,118,112,AC,o*(.35+.65*ss(1.85,2.0,t)));c.restore()
    def tag(k,v,a,col=AC,sz=66,x0=190,w0=700):
        if a>0:panel(c,x0,185,w0,205,a);label(c,k,248,a,col,36,4);txt(c,v,540,348,sz,(1,1,1),a)
    label(c,'MATEUS 2',250,win(t,3.7,6.9)*.9,AC,40,10)
    a=win(t,13.2,20.0);d=int(1+72*ss(15.9,19.3,t))
    if a>0:tag('REGISTRO CHINÊS · 5 a.C.','DIA '+(str(d) if d<71 else '70+'),a,AC,80)
    tag('CONJUNÇÃO · JUNHO DE 2 a.C.','JÚPITER + VÊNUS',win(t,22.9,28.9),AC,68)
    a=win(t,21.7,24.0,.3,.4)
    if a>0:
        C=cam((0,0,-6),(0,0,0),0,1300);k=ss(24.2,28.05,t);s=lerp(1.18,0,k);x,_,_,_=at(C,(-s,0,0));x2,_,_,_=at(C,(s,0,0));txt(c,'JÚPITER',x,1000,46,AC,a,LB);txt(c,'VÊNUS',x2,1000,46,(1,.93,.8),a,LB)
    tag("ESTRELA D'ALVA",'PLANETA VÊNUS',win(t,33.0,36.4),AC,72)
    a=win(t,37.0,39.7);label(c,'LUZ DO SOL REFLETIDA',262,a,AC,40,5)
    a=win(t,41.6,46.9,.4,.4)
    if a>0:label(c,'APOCALIPSE 22:16',222,a,AC,42,8)
    a=win(t,51.0,53.1);label(c,"ESTRELA D'ALVA",300,a,(1,.95,.85),44,8)
    a=win(t,53.3,59.4,.35,.35)
    if a>0:panel(c,190,165,700,170,a);label(c,'MADRUGADA DE 25/12',228,a,AC,38,4);txt(c,'DAS 3H ÀS 5H',540,306,66,(1,1,1),a)
    a=win(t,55.55,58.2,.2,.4)
    if a>0:
        C=cam((0,1.25,-5.2),(0,2.35,4),0,1150);hz=at(C,(0,1.25,500))[1];y0=hz-150;txt(c,'LESTE',540,y0,92,CC,a);c.set_source_rgba(*CC,a);yb=hz-28+8*math.sin(t*8);c.move_to(540,yb+24);c.line_to(504,yb-22);c.line_to(576,yb-22);c.close_path();c.fill()
    a=win(t,58.65,60.0,.15,.4)
    if a>0:c.set_source_rgba(1,1,1,.8*a);c.set_line_width(4);c.arc(CX+40,455,120-30*eo(58.65,59.0,t),0,7);c.stroke()
r.FL=[(28.05,.10),(12.3,.03),(58.75,.04)];r.SH=[(28.05,7)]
L=r.L;F=r.F;P=r.P;W=r.W;H=r.H
def frame3(t):
    B=np.zeros((H,W,3),np.float32)
    if t<3.4:sA3(B,t,1-ss(2.85,3.35,t),t)
    for a,b,f in((2.8,7.6,sB3),(6.95,12,sTr),(11.4,20.8,sC),(20.3,30,sD3),(29.3,40.3,sE),(39.4,47.8,sF),(46.9,50.7,sG),(49.7,62.3,sH),(59.6,63,sI)):
        if a<t<b:f(B,t)
    if t>61.0:sA3(B,t-END,ss(61.1,62.5,t),t)
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.42+cv2.GaussianBlur(q,(0,0),7)*.30+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.40
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=bgd3(t)
    fl=sum(a*math.exp(-(t-s)*9) for s,a in r.FL if 0<=t-s<1);k=sum(a*math.exp(-(t-s)*7) for s,a in r.SH if 0<=t-s<1)
    out=np.zeros((H,W,4),np.uint8);L.finish(P(B),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud3(c,t);r.caption(c,t);s.flush();return out
def bgd3(t):
    x=20+18*math.sin(t*2*math.pi/END);y=60+20*math.cos(t*2*math.pi/END);M=np.float32([[W/180,0,-x*W/180],[0,H/180*.62,-y*H/180*.62*.35]]);n=cv2.warpAffine(neb,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return f32(n[...,None]*np.float32([.045,.055,.19])+np.float32([.007,.010,.030]))
if __name__=='__main__':
    r.frame=frame3
    if sys.argv[1]=='s':
        import time;ims=[];tt=[]
        for x in map(float,sys.argv[3:]):z=time.time();o=frame3(x)[...,:3];tt.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        while len(ims)%6:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]));print(tt)
    else:
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../natal/seg/{i:02d}')
