# Video 8: neutrinos. Uso: python3 r8.py s <png> <tempos> | r <trechos>
import sys
from r3 import *
import r,t8
r.CAP=t8.CAP;END=t8.END;NF=t8.NF
Z8=np.random.default_rng(88)
LI=np.array([.62,1.,.28]);IN=np.array([.34,.36,1.]);RO=np.array([1.,.30,.62]);OU=np.array([1.,.70,.26]);AZ=np.array([.25,.55,1.]);CIN=np.array([.62,.68,.80])
r.CC=(.70,1.,.38)   # legenda verde-limao neste video
RGH=RG[:,[0,2,1]]
def c8(n,f):return cached('../neutrino/'+n,f)
# ---------- corpos (de pe, de frente para a camera em -z)
def corpo(hd=1.,ab=.0):
    c=[((0,1.63,0),(0,1.70,-.01),.088*hd,.10*hd),((0,1.45,0),(0,1.56,0),.05,.048),((-.10,1.31,0),(.10,1.31,0),.105,.105),((-.15,1.42,0),(.15,1.42,0),.052,.052),((0,1.28,0),(0,1.04,0),.125,.108),((-.07,.95,0),(.07,.95,0),.108,.108)]
    for s in(-1,1):
        c+=chain([(s*.195,1.405,0),(s*(.265+ab),1.14,.01),(s*(.30+ab*2.1),.90,-.03),(s*(.31+ab*2.4),.80,-.05)],[.050,.041,.031,.033]);c+=chain([(s*.085,.90,0),(s*.105,.50,-.01),(s*.115,.09,.02),(s*.125,.035,-.12)],[.083,.056,.040,.036])
    return c
BQ,BN=c8('corpo',lambda:surface(corpo(1.,.03),44000,34.))
KQ8,KN8=c8('crianca',lambda:surface([(tuple(np.array(a)*[1.05,.72 if a[1]<1.45 else .70,1.05]),tuple(np.array(b)*[1.05,.72 if b[1]<1.45 else .70,1.05]),ra*.74,rb*.74) for a,b,ra,rb in corpo(1.12,.035)],26000,34.))
_i=Z8.permutation(len(BQ));BQ,BN=BQ[_i],BN[_i]
VOL=(BQ-BN*(Z8.random((len(BQ),1))**1.2*.085)).astype(np.float32)   # pontos dentro do corpo
def pessoa(B,C,q,n,o,col,g,s=1.,li=(-.5,.7,-.5),rim=1.,size=.0052,a=0.,maxr=7,m=None):
    if a:q=rotY(q,a);n=rotY(n,a)
    if m:q=q[:m];n=n[:m]
    o=np.array(o,np.float32);sh=shade(q*s,n,(C[0],C[1]-o,C[2]),rim,li);draw(B,q*s+o,np.asarray(col)*(sh*g)[:,None],size*s,C,maxr=maxr)
# ---------- riscos de neutrinos
class Feixe:
    def __init__(s,n,box_,seed=0):
        R=np.random.default_rng(seed);s.p=((R.random((n,3))*2-1)*box_).astype(np.float32);s.b=np.array(box_,np.float32);s.v=.75+.5*R.random(n);s.w=(.35+.65*R.random(n)**2)
    def draw(s,B,C,t,d,g,col=LI,vel=9.,L=1.1,size=.0085,o=(0,0,0),near=.25,fog=None,maxr=5,seg=5):
        d=np.array(d,float);d/=np.linalg.norm(d);q=s.p+(d*(vel*t)*s.v[:,None]);q=(q+s.b)%(2*s.b)-s.b;q=q+np.array(o)
        e=np.ones(len(q))
        for j in range(3):e*=np.clip((1-np.abs((q[:,j]-o[j])/s.b[j]))*7,0,1)
        for k in range(seg):
            a=q-d*(L*k/seg);b=q-d*(L*(k+1.7)/seg);draw(B,a.astype(np.float32),np.asarray(col)*((1-k/seg)**1.3*2.1*g*s.w*e)[:,None],size*1.35*(1-.12*k),C,Q0=b,near=near,maxr=maxr,fog=fog)
        draw(B,q.astype(np.float32),WH*(.8*g*s.w*e)[:,None],size*1.5,C,near=near,maxr=maxr*1.5,fog=fog)
DIA=np.array([.62,-.86,.25])
F1=Feixe(210,(3.2,4.2,2.2),1);F1b=Feixe(60,(.34,1.7,.2),2)
SKQ=(sph(4200)*60).astype(np.float32);SKM=Z8.random(4200)**7*1.4+.08
def ceu8(B,C,g,t=0.):draw(B,SKQ+C[1],np.where((SKM>.55)[:,None],[1.,.8,.75],[.72,.8,1.])*(SKM*g*2.2*(.8+.2*np.sin(t*3+SKM*999)))[:,None],.05,C,maxr=2.3)
GR8=np.stack([(Z8.random(16000)*2-1)*6,0*Z8.random(16000),(Z8.random(16000)*2-1)*6],1).astype(np.float32)
# ---------- A abertura: o corpo atravessado
def furos(B,C,t,g,o=(0,0,0),col=LI,n=46,d=DIA):   # luz onde cada risco entra
    k=int(t*30)
    for i in range(n):
        ph_=(t*(1.3+.5*((i*37)%10)/10)+i*.618)%1
        if ph_<.22:x,y,_,_=at(C,BQ[(i*911+int(t*(1.3+.5*((i*37)%10)/10)+i*.618)*7919)%len(BQ)]+np.array(o));glow(B,x,y,4.5*(1-ph_/.22)+1,np.asarray(col)*.6+.4,1.0*g*(1-ph_/.22))
def sA8(B,t,g):
    if g<=0:return
    a=.35*math.sin(t*.35-.3);d=3.12-.22*ss(0,5.8,t);C=cam((d*math.sin(a),1.05,-d*math.cos(a)),(0,.86,0),.03*math.sin(t*.6),1350)
    ceu8(B,C,g*.8,t);draw(B,GR8,IN*(.16*g)*np.exp(-np.hypot(GR8[:,0],GR8[:,2])/1.6)[:,None],.008,C,maxr=4)
    pessoa(B,C,BQ,BN,(0,0,0),IN*.55+WH*.20,.46*g);draw(B,VOL[:16000],LI*(.030*g*(1+.7*math.sin(t*5))),.007,C,maxr=6)
    F1.draw(B,C,t,DIA,.42*g,o=(0,1,0));F1b.draw(B,C,t+3,DIA,.60*g,o=(0,1,0),L=.9);furos(B,C,t,g)
# ---------- B o que e: quase nada
GH=sph(9000).astype(np.float32);GH*=(np.abs(Z8.normal(size=(9000,1)))*.20+.03)
def sB8(B,t):
    g=win(t,5.75,10.0,.4,.45)
    if g<=0:return
    C=cam((.5*math.sin(t*.5),.15,-3.3+.5*ss(5.8,10,t)),(0,0,0),.1*math.sin(t*.5),1300);ceu8(B,C,g*.5,t);k=lerp(1.,.42,ss(8.5,9.8,t));pu=1+.10*math.sin(t*6)
    q=rotY(GH,t*1.6)*pu;draw(B,q,(LI*.8+WH*.2)*(.13*g*k),.010,C,focus=3,coc=.05,maxr=9);x,y,_,_=at(C,(0,0,0));glow(B,x,y,15,LI*.7+.3,1.2*g*k)
    for j in range(4):   # ondas suaves, sem orbita
        u=(t*.42+j/4)%1;R_=40+430*u;px,py=x+RG[:,0]*R_,y+RG[:,1]*R_;dots(B,px,py,px,py,2.6,np.tile(LI*(.34*g*k*(1-u)**1.6*min(u*6,1)),(len(RG),1)))
    e=win(t,7.0,8.4,.25,.35)*g   # cargas + e - passam reto: ele nao sente
    if e>0:
        for i in range(10):
            s=1 if i%2 else -1;u=((t-6.9)*.55+i*.1)%1;x=(-.1+1.2*u)*W;y=430+i*78;c=RO if s>0 else AZ;l=np.linspace(-17,17,24);dots(B,x+l,0*l+y,x+l,0*l+y,3.2,np.tile(c*(.5*e),(24,1)))
            if s>0:dots(B,0*l+x,y+l,0*l+x,y+l,3.2,np.tile(c*(.5*e),(24,1)))
# ---------- C o Sol
SO=sph(60000).astype(np.float32);_n=np.zeros(60000)
for _ in range(26):
    _v=sph(1)[0];_f=5+14*Z8.random();_n+=np.sin(SO@_v*_f+Z8.random()*6.28)
SON=np.clip(_n/_n.std()*.32+.5,0,1);NUC=(sph(16000)*(Z8.random((16000,1))**.45*.30)).astype(np.float32);SD=sph(260);SV=Z8.random(260)
TER8=EQ[::2];TEL=EL[::2]
def sC8(B,t):
    g=win(t,9.7,14.35,.45,.45)
    if g<=0:return
    z=ss(11.35,12.6,t);d=lerp(3.7,24,z**1.4);C=cam((0,.5*d*.12,-d),(0,0,0),.0,1300);sx=lerp(0,-250,z);sy=lerp(0,-330,z)
    ceu8(B,C,g*.6,t);T=np.zeros_like(B);q=rotY(SO,t*.16);cut=(q[:,0]>-.02)&(q[:,1]>-.02)&(q[:,2]<.0);f=np.clip(-q[:,2],0,1);n=np.clip(SON+.18*np.sin(t*2.2+SON*30),0,1)
    c=lerp(np.array([1.,.26,.06]),np.array([1.,.78,.34]),n[:,None])*((.20+.55*f)*(.45+n)*(q[:,2]<.15))[:,None];m=~cut;draw(T,q[m],c[m]*(.34*g*(1-.55*z)),.0095*(1+2.2*z),C,maxr=6)
    # paredes do corte: camadas ate o nucleo
    if z<.9:
        rr_=np.linspace(.30,.985,60);an=np.linspace(0,np.pi/2,90);R_,A_=np.meshgrid(rr_,an);R_=R_.ravel();A_=A_.ravel()
        for w in((R_*np.cos(A_),R_*np.sin(A_),0*R_),(R_*np.cos(A_),0*R_,-R_*np.sin(A_)),(0*R_,R_*np.cos(A_),-R_*np.sin(A_))):draw(T,np.stack(w,1),lerp(np.array([1.,.80,.45]),np.array([.8,.16,.05]),((R_-.3)/.7)[:,None])*(.13*g*(1-z)),.012,C,maxr=7)
    draw(T,rotY(NUC,t*.8),(WH*.5+OU*.6)*(.16*g*(1-.6*z)),.011,C,maxr=8)
    for i in range(3):
        u=((t-9.7)*1.7*SV[:]+SV*7+i*.33)%1;R_=.12+(2.6+7*z)*u;a=SD*R_[:,None];b=SD*(R_*.86-.05)[:,None];draw(T,a.astype(np.float32),LI*(.85*g*(1-u)**1.2*np.minimum(u*8,1))[:,None],.0085*(1+2*z),C,Q0=b.astype(np.float32),maxr=5)
    if z>0:
        M=np.float32([[1,0,sx],[0,1,sy]]);T=cv2.warpAffine(T,M,(W,H));glow(B,CX+sx,CY+sy,40,OU,.7*z*g)
        e=ss(12.0,12.7,t)*g;ex_,ey_=825.,1090.;q=rotX(rotY(TER8,t*.3),-.3);v=q[:,2]<.1;px=ex_+q[v,0]*112;py=ey_-q[v,1]*112;lt=np.clip(-(q[v,0]*.6)+q[v,1]*.6-q[v,2]*.25+.15,.05,1);dots(B,px,py,px,py,1.9,np.where(TEL[v][:,None],np.array([.35,1.,.6]),np.array([.12,.35,1.])*.8)*(.42*e*lt)[:,None])
        x0,y0=CX+sx,CY+sy;dx,dy=ex_-x0,ey_-y0;L_=math.hypot(dx,dy);nx,ny=-dy/L_,dx/L_
        for i in range(120):
            u=(t*.55*(.8+.4*SV[i])+SV[i]*9)%1.15;o=(SD[i,0])*lerp(22,95,u);l=np.linspace(0,.05,9);uu=u-l;ok=(uu>.10);px=x0+dx*uu+nx*o;py=y0+dy*uu+ny*o;dots(B,px[ok],py[ok],px[ok],py[ok],2.1,(LI*(.75*e))*(1-l[ok]/.055)[:,None])
    B+=T
# ---------- D a Terra inteira, a noite
F4=Feixe(330,(2.6,4.2,1.8),4)
def sD8(B,t):
    g=win(t,14.0,19.15,.4,.45)
    if g<=0:return
    k=ss(14,19,t);z=ss(18.0,19.2,t)**2;C=cam((.5*math.sin(t*.25),.55+1.0*z,-5.4+2.6*z),(0,.0+.95*z,0),0,1250);ceu8(B,C,g*.8,t);R_=1.42
    x,y,_,_=at(C,(0,-3.35,1.6));glow(B,x,min(y,1700),150,OU,.42*g)
    q=rotX(rotY(EQ,.10*t+1.2),-.35);v=np.clip(-q[:,2]*2.2+.35,.05,1);sol=np.clip(-q[:,1]*1.25+.05,0,1);c=np.where(EL[:,None],np.array([.40,1.,.60]),np.array([.12,.30,.95])*.7)*(v*(.10+.9*sol))[:,None]+np.where(EL[:,None],OU*.9,0)*((np.sin(np.arange(len(q))*77.7)>.90)*np.clip(q[:,1]*2,0,1)*v)[:,None]
    draw(B,q*R_,c*(.40*g),.0125,C,maxr=6);th=TH;px,py=[],[];L_=RG*R_*1.02;draw(B,L_,AZ*(.55*g*np.clip(.65-L_[:,1]*.5,0.15,1))[:,None],.014,C,maxr=6)
    F4.draw(B,C,t,(0.04,1,.05),.50*g,vel=6.5,L=1.0,size=.011,fog=None)
    x,y,_,kk=at(C,(0,R_*1.02,0));glow(B,x,y,10+2*math.sin(t*7),WH,1.1*g*ss(15.9,16.3,t))
# ---------- E a cama
LIE=np.stack([BQ[:,1]-.9,-BQ[:,2]*.95,BQ[:,0]],1);LIN=np.stack([BN[:,1],-BN[:,2],BN[:,0]],1)
def _q(*a):return box(*a).astype(np.float32)
MOV=[(_q(-1.12,1.15,.36,.56,-.56,.56,15000),IN*.55+WH*.10),(_q(-1.18,1.22,.24,.36,-.60,.60,8000),np.array([.55,.30,.20])),(_q(1.16,1.26,.05,1.02,-.60,.60,7000),np.array([.60,.32,.20])),(_q(.66,1.08,.56,.63,-.36,.36,5000),WH*.07)]+[(_q(x,x+.09,0,.24,z,z+.09,700),np.array([.5,.27,.18])) for x in(-1.15,1.12) for z in(-.57,.48)]
_bx=np.linspace(-1.12,.28,170);_bz=np.linspace(-.60,.60,110);_X,_Z=np.meshgrid(_bx,_bz);_X=_X.ravel();_Z=_Z.ravel();_h=np.maximum(.21*np.exp(-(_Z/.23)**2)*(1+.12*np.sin(_X*9)),0)+.012*np.sin(_X*23+_Z*17);CO=np.stack([_X,.585+_h,_Z],1).astype(np.float32);COL=np.clip(.45+1.3*_Z*np.exp(-(_Z/.3)**2)*-1.6+.25*np.sin(_X*23+_Z*17),.08,1)
FL8=np.stack([(Z8.random(15000)*2-1)*3.4,0*Z8.random(15000),(Z8.random(15000)*2-1)*3],1).astype(np.float32);F5=Feixe(230,(1.9,2.6,1.2),5);F5b=Feixe(90,(1.0,2.4,.45),6)
def sE8(B,t):
    g=win(t,18.75,21.15,.4,.4)
    if g<=0:return
    k=ss(18.7,21.2,t);a=-.34+.20*k;d=4.1-.35*k;C=cam((d*math.sin(a),1.75-.25*k,-d*math.cos(a)),(.06,.62,0),0,1250);draw(B,FL8,IN*(.22*g)*np.exp(-np.hypot(FL8[:,0],FL8[:,2])/1.7)[:,None],.011,C,maxr=5)
    # janela com lua
    for x0 in(-1.5,-.95,-.4):s=np.linspace(1.55,2.75,140);draw(B,np.stack([0*s+x0,s,0*s+1.7],1),IN*(.5*g),.013,C,maxr=5)
    for y0 in(1.55,2.15,2.75):s=np.linspace(-1.5,-.4,120);draw(B,np.stack([s,0*s+y0,0*s+1.7],1),IN*(.5*g),.013,C,maxr=5)
    x,y,_,_=at(C,(-.72,2.45,1.75));glow(B,x,y,26,WH,.7*g)
    for q,c in MOV:draw(B,q,c*(.13*g)*(.5+.6*np.clip(q[:,1:2],0,1)),.0085,C,maxr=5)
    m=LIE[:,0]>.12;q=LIE[m]+np.array([0.02,.70,0],np.float32);n=LIN[m];draw(B,q,(np.array([1.,.62,.45]))*(shade(q,n,C,.9,(-.4,.9,-.3))*.20*g)[:,None],.0075,C,maxr=6);draw(B,CO,(IN*.9+RO*.10)*(COL*.10*g)[:,None],.0085,C,maxr=5)
    F5.draw(B,C,t,(.03,1,.04),.42*g,vel=6.,L=.8,o=(0,1.2,0));F5b.draw(B,C,t,(.03,1,.04),.62*g,vel=6.,L=.7,o=(0,1.2,0))
# ---------- F muro (largura x = espessura) de chumbo
_m=[];_mc=[]
for i in range(-7,8):
    for j in range(-6,6):
        p=np.stack([Z8.random(560)*.0-2.1,(Z8.random(560)*.93+.035),Z8.random(560)*.94+.03],1);p[:,1]=(p[:,1]+j)*.5;p[:,2]=(p[:,2]+i+(j%2)*.5)*.62;_m.append(p);_mc.append(np.full(560,.55+.45*Z8.random()))
for i in range(-6,6):
    for j in range(-6,6):
        p=np.stack([(Z8.random(480)*.94+.03+i+(j%2)*.5)*.35,(Z8.random(480)*.93+.035+j)*.5,0*Z8.random(480)-2.2],1);p[:,0]=np.clip(p[:,0],-2.1,2.1);_m.append(p);_mc.append(np.full(480,(.55+.45*Z8.random())*.55))
MU=np.concatenate(_m).astype(np.float32);MUC=np.concatenate(_mc);MU[:,1]*=.60;F6=Feixe(330,(6,2.9,2.6),7)
def sF8(B,t):
    g=win(t,20.85,26.0,.4,.45)
    if g<=0:return
    k=ss(20.9,26,t);a=-.60+.24*k;d=9.6-.6*k;C=cam((d*math.sin(a),1.1,-d*math.cos(a)),(0,-.1,0),0,1250);sh=.75
    draw(B,MU,CIN*(.20*g*MUC*sh)[:,None],.0125,C,maxr=6)
    e=ss(23.9,24.7,t);F6.draw(B,C,t,(1,.0,.0),(.34+.30*e)*g,vel=7,L=1.5,size=.014)
# ---------- G o olho que nao ve
F7=Feixe(260,(4.2,5.2,3),8);_oa=Z8.random(42000)*6.283;_or=66+(168-66)*Z8.random(42000)**.8;_of=.35+.65*(.5+.5*np.sin(_oa*61+3*np.sin(_oa*7)+_or*.03))*(.5+.5*np.sin(_oa*23));_ex=(Z8.random(16000)*2-1)*405;_ev=Z8.random(16000)
def palp(x,ab):u=np.clip(1-(x/410)**2,0,1);return -215*u**.85*ab+20*(x/410),150*u**.95*(.35+.65*ab)*.9+20*(x/410)
def sG8(B,t):
    g=win(t,25.7,28.75,.35,.4)
    if g<=0:return
    ab=1-math.exp(-((t-26.75)/.085)**2)*.97;C=cam((0,0,-8),(0,0,0),0,1250);cx,cy=CX,CY+10;ceu8(B,C,g*.5,t);gx_=26*math.sin(t*2.1);gy_=10*math.sin(t*1.7);pu=66+8*math.sin(t*3)
    rr_=pu+(_or-66)*(168-pu)/102;x=rr_*np.cos(_oa)+gx_;y=rr_*np.sin(_oa)+gy_;u,l=palp(x,ab);ok=(y>u+4)&(y<l-4);c=lerp(np.array([1.,.80,.36]),np.array([.10,.62,.60]),np.clip((rr_-66)/80,0,1)[:,None])*(_of*np.where(rr_>158,.35,1.))[:,None];dots(B,(cx+x)[ok],(cy+y)[ok],(cx+x)[ok],(cy+y)[ok],1.7,c[ok]*(.36*g))
    u,l=palp(_ex,ab);y=u+(l-u)*_ev;ok=np.hypot(_ex-gx_,y-gy_)>172;dots(B,(cx+_ex)[ok],(cy+y)[ok],(cx+_ex)[ok],(cy+y)[ok],2.0,np.tile(WH*(.13*g),(ok.sum(),1))*(1-.75*np.abs(_ex[ok]/405))[:,None])
    x=np.linspace(-410,410,1500);u,l=palp(x,ab)
    for yy,m,rd in((u,1.,3.6),(l,.6,2.6),(u-46*np.clip(1-(x/430)**2,0,1)-6,.35,2.4)):dots(B,cx+x,cy+yy,cx+x,cy+yy,rd,np.tile(np.array([1.,.62,.48])*(.62*m*g),(1500,1)))
    for i in range(34):   # cilios
        x0=-385+i*23.3;u0,_=palp(np.array([x0]),ab);s_=np.linspace(0,1,40);ln=62+22*math.sin(i*2.2);an=x0/410*.85;px=cx+x0+ln*s_*math.sin(an);py=cy+u0[0]-ln*(s_*math.cos(an)-.35*s_**2)*(2*ab-1);dots(B,px,py,px,py,2.6*(1-s_)+.8,np.tile(np.array([1.,.62,.48])*(.55*g),(40,1))*(1-.6*s_)[:,None])
    if ab>.6:glow(B,cx+gx_-52,cy+gy_-58,11,WH,1.1*g*ab)
    F7.draw(B,C,t,(.55,-.75,.3),.50*g,vel=9,L=1.6,size=.012)
# ---------- H o tanque (escala: 1 = 10 m; ~11 mil sensores)
TR8,TH8=1.95,4.14
_na=172;_nr=57;_a,_r=np.meshgrid(np.arange(_na)*2*np.pi/_na,(np.arange(_nr)+.5)/_nr*TH8-TH8/2);PW=np.stack([TR8*np.cos(_a.ravel()),_r.ravel(),TR8*np.sin(_a.ravel())],1)
_g=np.arange(-27,28)*.0707;_x,_z=np.meshgrid(_g,_g);_k=np.hypot(_x,_z)<TR8-.03;PD=np.stack([_x[_k],0*_x[_k],_z[_k]],1);PM=np.concatenate([PW,PD-[0,TH8/2,0],PD+[0,TH8/2,0]]).astype(np.float32);PMN=np.concatenate([-PW*[1,0,1]/TR8,PD*0+[0,1,0],PD*0-[0,1,0]]);PMR=Z8.random(len(PM))
def tanque(B,C,g,lum,cor=None,near=.12):
    v=C[1]-PM;d=np.linalg.norm(v,axis=1);f=np.clip((PMN*v).sum(1)/d,0,1);b=lum*g*(.30+.70*f)*np.exp(-d/5.5)
    draw(B,PM,np.array([1.,.56,.16])*(b*.42)[:,None],.030,C,maxr=60,near=near)
    draw(B,PM+(PMN*.012+np.array([0,.008,0])).astype(np.float32),np.array([1.,.86,.60])*(b*.75)[:,None],.0085,C,maxr=20,near=near)
    if cor is not None:draw(B,PM,cor*g,.034,C,maxr=66,near=near)
WAQ=np.stack([(q_:=Z8.random(26000)**.5*TR8)*np.cos(a_:=Z8.random(26000)*6.283),0*q_,q_*np.sin(a_)],1).astype(np.float32)
_bo=[((-.10,.0,0),(.10,.0,0),.026,.026)];BOQ=np.concatenate([np.stack([.15*np.cos(TH)*m,0*TH+h,.075*np.sin(TH)*m],1) for m,h in((1,.03),(1.02,.02),(.95,.01),(.88,0),(.7,-.01),(.5,-.012),(.3,-.013))]).astype(np.float32)
def sH8(B,t):
    g=win(t,28.4,32.65,.4,.45)
    if g<=0:return
    k=ss(28.4,32.6,t);a=.6+.32*(t-28.4);y=-1.45+.75*k;C=cam((1.45*math.cos(a),y+1.05,1.45*math.sin(a)),(-.5*math.cos(a),y+.42+.25*k,-.5*math.sin(a)),0,900);wl=y
    ab=PM[:,1]>wl;v=C[1]-PM;tanque(B,C,g,1.25*np.where(ab,1.,.0))
    m=PM*np.array([1,-1,1],np.float32)+np.array([0,2*wl,0],np.float32);w=ab&(PM[:,1]<wl+3.4);m=m[w];m=m+np.stack([.012*np.sin(m[:,1]*46+t*3+m[:,0]*8),0*m[:,1],.012*np.cos(m[:,1]*40+t*2.4)],1).astype(np.float32);d=np.linalg.norm(C[1]-m,axis=1);draw(B,m,np.array([.55,.62,.50])*(.26*g*np.exp(-d/4.)*(.6+.4*np.sin(m[:,1]*46+t*3+m[:,0]*8)))[:,None],.030,C,maxr=50)
    q=WAQ+np.array([0,wl,0],np.float32);rp=(.5+.5*np.sin(WAQ[:,0]*31+WAQ[:,2]*9+t*2.1+1.6*np.sin(WAQ[:,2]*6-t)))*(.6+.4*np.sin(WAQ[:,2]*37-WAQ[:,0]*13+t*2.7));draw(B,q,np.array([.20,.62,.95])*(.24*g*np.clip(rp,0,1)**2)[:,None],.0085,C,maxr=6)
    o=np.array([.15*math.sin(t*.3),wl,.12],np.float32);c=.9;bq=rotY(BOQ,.5+.1*t)+o;draw(B,bq,np.array([1.,.35,.25])*(.10*g),.0060,C,maxr=6)
    for dx in(-.05,.06):p=np.array([dx,0,0])@np.array([[math.cos(.5+.1*t),0,math.sin(.5+.1*t)],[0,1,0],[0,0,1]]);pessoa(B,C,BQ,BN,o+np.array([dx*math.cos(.5+.1*t),.015,-dx*math.sin(.5+.1*t)*0+dx*.2],np.float32),WH,.055*g,s=.115,a=t*.1,m=5000,size=.03,maxr=3)
# ---------- I corte da montanha
MX=np.linspace(-1,1,1080);_rg=np.random.default_rng(5)
def _perf(x):return 640-330*np.exp(-((x-540)/300)**2)-70*np.exp(-((x-250)/120)**2)-90*np.exp(-((x-860)/130)**2)+18*np.sin(x*.021)+9*np.sin(x*.057+1)+5*np.sin(x*.13)
_mx=_rg.random(90000)*1080;_my=_rg.random(90000);_mt=_perf(_mx);MNY=_mt+_my**1.25*(1330-_mt);MNL=.5+.5*np.sin((MNY+.12*np.abs(_mx-540)+20*np.sin(_mx*.012))*.075);SNW=np.clip(1-(MNY-_mt)/60,0,1)*(_mt<470)
F8=Feixe(150,(3.4,5,1.),9)
def sI8(B,t):
    g=win(t,32.3,34.75,.35,.4)
    if g<=0:return
    k=ss(32.3,34.7,t);z=1+.10*k;X=540+(_mx-540)*z;Y=790+(MNY-790)*z-20*k;C=cam((0,0,-8),(0,0,0),0,1250);ceu8(B,C,g*.8,t)
    in_=(np.abs(X-540)<74)&(np.abs(Y-1075)<92);c=lerp(np.array([.34,.22,.42]),np.array([.62,.36,.30]),MNL[:,None])*(.16+.50*np.exp(-(MNY-_mt)/20))[:,None]+WH*(.5*SNW)[:,None];c=c*(~in_)[:,None];dots(B,X,Y,X,Y,1.9,c*(.62*g*np.clip((1330-Y)/190,0,1))[:,None])
    for yy in np.linspace(1000,1150,22):s=np.linspace(-62,62,18);dots(B,540+s,0*s+yy,540+s,0*s+yy,3.,np.tile(np.array([1.,.62,.22])*(.75*g),(18,1))*(.55+.45*np.abs(s)/62)[:,None])
    glow(B,540,1075,30,AZ,.35*g);h=ss(32.6,34.0,t);s=np.linspace(0,h,240);yy=300+s*(985-300);dots(B,0*s+540,yy,0*s+540,yy,2.6,np.tile(LI*(.55*g),(240,1)));glow(B,540,300+h*685,8,LI,1.1*g)
    F8.draw(B,C,t,(.35,-1,0),.26*g,vel=7,L=1.,size=.012)
# ---------- J aneis de luz azul
EVT=[(36.35,(-.5,.5,.3),(.55,-.15,.9)),(37.6,(.6,-.5,-.1),(-.75,.10,.75)),(38.55,(0,.15,-.3),(.05,-.02,1.))]
def sJ8(B,t):
    g=win(t,34.4,40.3,.4,.5)
    if g<=0:return
    k=ss(34.4,40.2,t);a=.22*math.sin((t-34.4)*.35)-.1;C=cam((1.2*math.sin(a),.05,-1.62+.25*k),(0,0,1.6),.05*math.sin(t*.5),820);cor=np.zeros((len(PM),3));dim=.26
    for te,v,d in EVT:
        if t<te:continue
        u=t-te;v=np.array(v);d=np.array(d)/np.linalg.norm(d);w=PM-v;L_=np.linalg.norm(w,axis=1);an=np.degrees(np.arccos(np.clip(w@d/L_,-1,1)));hit=np.exp(-((an-42)/3.6)**2)*(PMR>.22)+.10*(PMR>.985);tt_=np.clip((u*6.5-L_)*5,0,1)*math.exp(-max(u-.5,0)*(1.7 if te<38 else .55));cor+=(np.array([.22,.55,1.])*(hit*tt_*1.35)[:,None])
        s=min(u*6.5,3.2);n=2600;ph_=np.arange(n)*2.399;e1=np.cross(d,[0,1,0]);e1/=np.linalg.norm(e1);e2=np.cross(d,e1);ca,sa=math.cos(math.radians(42)),math.sin(math.radians(42));rr_=s*(.55+.45*np.sqrt(np.arange(n)/n));q=v+rr_[:,None]*(ca*d+sa*(np.cos(ph_)[:,None]*e1+np.sin(ph_)[:,None]*e2));ok=(np.hypot(q[:,0],q[:,2])<TR8)&(np.abs(q[:,1])<TH8/2);f=math.exp(-u*2.6)
        if f>.02 and ok.any():draw(B,q[ok].astype(np.float32),AZ*(.75*g*f),.010,C,maxr=7)
        if u<.5:x,y,_,_=at(C,v);glow(B,x,y,26*(1-u/.5)+2,WH*.6+AZ*.5,1.5*g*(1-u/.5));l=np.linspace(0,1,120)[:,None];draw(B,(v-d*2.2*(1-l)).astype(np.float32),LI*(.9*g*(1-u/.5))*l,.010,C,maxr=6)
    tanque(B,C,g,dim,cor)
# ---------- K 1987
def espiral(n,seed):
    R=np.random.default_rng(seed);rr_=R.gamma(2.0,.30,n);arm=R.integers(0,4,n);a=arm*np.pi/2+2.5*np.log(rr_+.18)+R.normal(size=n)*(.20+.12*rr_);b=R.random(n)<.24;rr_=np.where(b,np.abs(R.normal(size=n))*.24,rr_);a=np.where(b,R.random(n)*6.283,a);z=R.normal(size=n)*np.where(b,.10,.022);q=np.stack([rr_*np.cos(a),z,rr_*np.sin(a)],1)
    c=np.where(b[:,None],[1.,.80,.52],np.where((R.random(n)<.06)[:,None],[1.,.35,.6],[.50,.62,1.]));return q[rr_<2.6].astype(np.float32),(c*(.4+.6*R.random(n)[:,None]))[rr_<2.6]
GQ,GC=espiral(60000,3);_r8=np.random.default_rng(4);NM=np.concatenate([_r8.normal(size=(5200,3))*[.20,.09,.13],_r8.normal(size=(2600,3))*[.10,.05,.07]+[.12,.05,0]]).astype(np.float32);SNP=np.array([.55,1.42,-.1],np.float32);TSN=43.0
def sK8(B,t):
    g=win(t,39.9,45.35,.5,.4)
    if g<=0:return
    k=ss(40,45,t);z=ss(41.3,43.0,t);tg=lerp(np.array([0,.35,0]),SNP*.80,z);d=lerp(6.2,3.9,z);C=cam(tg+np.array([.7*math.sin(t*.15),d*.42,-d*.9]),tg,.0,1250);ceu8(B,C,g*.55,t)
    draw(B,rotY(GQ,.05*t),GC*(.11*g),.0075,C,maxr=5);draw(B,NM+SNP,np.array([.70,.72,1.])*(.075*g),.0075,C,maxr=5)
    x,y,_,kk=at(C,SNP);pre_=win(t,41.6,43.05,.6,.05);glow(B,x,y,3+3*pre_*(1+.4*math.sin(t*40)),RO,.9*g*pre_)
    if t>TSN:
        u=t-TSN;f=math.exp(-u*1.1);glow(B,x,y,16+70*(1-math.exp(-u*5))*f,np.array([1.,.80,.88]),(1.7*f+.35)*g)
        for i in range(4):an=i*math.pi/2+.3;l=np.linspace(0,1,150)**1.3;dd=l*420*(1-math.exp(-u*6))*(f+.18);dots(B,x+dd*math.cos(an),y+dd*math.sin(an),x+dd*math.cos(an),y+dd*math.sin(an),2.5*(1-l)+.8,np.tile(WH*(.8*g*(f+.12)),(150,1))*((1-l)**1.6)[:,None])
        for j,(v,cc) in enumerate(((1.5,LI),(1.42,LI),(.50,RO))):
            R_=u*v;q=SD if j<2 else sph(900);n=8 if j<2 else 1
            for h in range(n):
                qq=rotY(SD.astype(np.float32),h*.9+j) if j<2 else q.astype(np.float32);draw(B,(qq*R_+SNP).astype(np.float32),cc*((.55 if j<2 else .35)*g*math.exp(-u*.45)),.0075,C,Q0=(qq*max(R_-.13,0)+SNP).astype(np.float32) if j<2 else None,maxr=5)
# ---------- L atravessaram todo mundo
CRW=[(x*.92+.30*((j%2)-.5)+.10*math.sin(j*7+x*3),j*1.25,math.sin(x*5.1+j*2.3)*.9,.90+.14*math.sin(x*3.7+j*1.9)) for j in range(5) for x in range(-3-(j>1),4+(j>1))];CRW.sort(key=lambda p:-p[1])
F9=Feixe(420,(5.5,3.6,4.2),10);HUE=[IN,np.array([.75,.45,1.]),np.array([.40,.65,1.]),RO*.8+.1,np.array([.45,.85,.95])]
def sL8(B,t):
    g=win(t,45.0,48.15,.4,.4)
    if g<=0:return
    k=ss(45,48.2,t);C=cam((.5*math.sin(t*.4),2.15+.2*k,-4.9+.5*k),(0,1.0,1.7),0,1150);ceu8(B,C,g*.8,t);draw(B,GR8*1.4+np.array([0,0,2],np.float32),IN*(.14*g),.010,C,maxr=4,fog=(6,4));fr=-5+11*cl((t-45.75)/1.4)
    for i,(x,z,a,s) in enumerate(CRW):
        ch=(i*5)%7==0;q,n=(KQ8,KN8) if ch else (BQ,BN);w=x*.75-z*.3;e=math.exp(-((fr-w)/.8)**2);af=.35*ss(-.3,.8,fr-w);pessoa(B,C,q,n,(x,0,z),HUE[i%5]*.75+.10+LI*(1.3*e+.25*af),.46*g*math.exp(-z*.10),s=s,a=a,m=9000 if z<2 else 5000,size=.0085,maxr=5)
    F9.draw(B,C,t,(.75,-.55,-.1),.55*g*ss(45.5,46.0,t),vel=11,L=1.6,size=.012,o=(0,1.8,2))
# ---------- M so 25
F10=Feixe(520,(4.2,6.6,2),11);P25=[(CX+(i%5-2)*150,CY+(i//5-2)*150) for i in range(25)];O25=Z8.permutation(25)
def sM8(B,t):
    g=win(t,47.8,50.6,.35,.35)
    if g<=0:return
    C=cam((0,0,-8),(0,0,0),0,1200);F10.draw(B,C,t,(.35,-1,.0),.13*g,vel=8,L=1.4,size=.012)
    for i,(x,y) in enumerate(P25):
        t0=47.95+O25[i]*.036
        if t<t0:continue
        u=t-t0;p=math.exp(-u*5);glow(B,x,y,11+16*p,AZ*.65+.35,(1.0+1.2*p)*g);R_=20+34*(1-math.exp(-u*5));px,py=x+RG[::3,0]*R_,y+RG[::3,1]*R_;dots(B,px,py,px,py,2.4,np.tile(AZ*(.8*g),(len(px),1)))
# ---------- N o corpo tambem produz
_ne=900;_ri=Z8.integers(0,len(VOL),_ne);EMP=VOL[_ri];EMD=sph(_ne).astype(np.float32);EMD[:,2]*=.6;EMF=Z8.random(_ne);EMV=.8+.4*Z8.random(_ne)
def emite(B,C,t,g,P=EMP,D=EMD,per=1.5,vel=2.6,L=.38,size=.0075,o=(0,0,0),s=1.,m=None,t0=-99,maxr=5):
    n=m or len(P);u=((t/per+EMF[:n])%1)*per;ok=(t-u)>t0;ok&=u>0;P,D,u,v=P[:n][ok]*s+np.array(o,np.float32),D[:n][ok],u[ok],EMV[:n][ok]*vel;f=np.exp(-u*1.5)*np.minimum(u*14,1);a=P+D*(u*v)[:,None];b=P+D*np.maximum(u*v-L,0)[:,None]
    draw(B,a.astype(np.float32),LI*(1.15*g*f)[:,None],size,C,Q0=b.astype(np.float32),maxr=maxr,near=.2);e=np.exp(-(u/.10)**2);draw(B,P.astype(np.float32),(OU*.6+WH*.5)*(.9*g*e)[:,None],size*1.8*s,C,maxr=9)
def sN8(B,t):
    g=win(t,50.3,60.55,.45,.5)
    if g<=0:return
    k=ss(50.4,53.5,t);z=ss(54.0,55.4,t)-ss(57.3,59.4,t)*1.15;a=-.5+.105*(t-50.4);d=3.6-.75*z;C=cam((d*math.sin(a),1.15,-d*math.cos(a)),(0,.98+.02*z,0),.03*math.sin(t*.7),1350);ceu8(B,C,g*.7,t);draw(B,GR8,IN*(.13*g)*np.exp(-np.hypot(GR8[:,0],GR8[:,2])/1.6)[:,None],.008,C,maxr=4)
    on=ss(52.5,53.6,t);pessoa(B,C,BQ,BN,(0,0,0),IN*.55+WH*.22,.50*g*(1-.45*on));q=VOL[:22000];tw=np.maximum(np.sin(t*4+np.arange(22000)*1.7),0)**8;draw(B,q,OU*(.022*on*g+.15*on*g*ss(54,54.8,t)*tw)[:,None],.0062,C,maxr=7)
    if t>52.4:
        for h in range(2):emite(B,C,t+h*.37,g*on,D=rotY(EMD,h*2.1),P=EMP if h==0 else VOL[(_ri*7+13)%len(VOL)],t0=52.4+h*.37,vel=lerp(2.4,4.2,ss(57.6,59.,t)),L=lerp(.34,.75,ss(57.6,59.,t)))
# ---------- O crianca e as estrelas
EST=[((-1.5,2.0,.3),AZ*.5+.5,'ALFA CENTAURI','4,4 ANOS-LUZ',1.),((1.65,-1.35,.2),WH,'SÍRIUS','8,6 ANOS-LUZ',1.95)]
def camO(t):z=ss(61.9,63.3,t);d=lerp(3.0,9.0,z);return cam((.3*math.sin(t*.4),lerp(.85,.25,z),-d),(0,lerp(.70,.1,z),0),0,1300),z
def sO8(B,t):
    g=win(t,60.15,64.85,.45,.5)
    if g<=0:return
    C,z=camO(t);ceu8(B,C,g*(.6+.5*z),t);s=lerp(1.,.42,z);pessoa(B,C,KQ8,KN8,(0,-.25*z,0),OU*.45+WH*.35,.55*g,s=s,a=.25*math.sin(t*.6),li=(-.4,.8,-.4),size=.0068);x,y,_,_=at(C,(0,.7*s-.25*z,0));glow(B,x,y,40,OU,.10*g)
    n=900;Rm=.05+4.85*ss(60.7,64.4,t)
    for h in range(3):
        D=rotY(sph8,h*1.3+.2);u=(EMF+h*.33+(t-60)*.10)%1;R_=Rm*(.35+.65*u**.5);a=D*R_[:,None]+[0,.86*s-.25*z,0];b=D*np.maximum(R_-.10-.16*z,0)[:,None]+[0,.86*s-.25*z,0];draw(B,a.astype(np.float32),LI*(.70*g*ss(60.7,61.3,t)*(.35+.65*u))[:,None],.0050*(1+2.2*z),C,Q0=b.astype(np.float32),maxr=5)
    for p,c,_,_,R_ in EST:
        x,y,_,_=at(C,p);e=z*g
        if e>0:star(B,x,y,24,e*.9,t,c)
sph8=sph(900).astype(np.float32);sph8[:,2]*=.55
# ---------- P a galaxia e a figura
F11=Feixe(80,(1.2,3.6,1.5),12)
def sP8(B,t):
    g=ss(64.4,65.3,t)*(1-ss(END-.75,END-.05,t))
    if g<=0:return
    k=ss(64.4,70,t);C=cam((.10*math.sin(t*.4),1.02,-4.1+.35*k),(0,1.50+.06*k,0),0,1150);ceu8(B,C,g,t)
    q=rotX(rotY(GQ,.05*t),-.95)*2.45;c,s=math.cos(.42),math.sin(.42);q=q@np.array([[c,s,0],[-s,c,0],[0,0,1]],np.float32)+np.array([.1,5.35,9.],np.float32);draw(B,q,GC*(.17*g),.022,C,maxr=5)
    draw(B,GR8+np.array([0,0,1],np.float32),IN*(.20*g)*np.exp(-np.hypot(GR8[:,0],GR8[:,2])/2.2)[:,None],.009,C,maxr=4);pessoa(B,C,BQ,BN,(0,0,0),IN*.6+WH*.2,.62*g,a=math.pi-.25,li=(.2,.9,.5))
    u=((t*.22+EMF[:420])%1);P_=VOL[_ri[:420]];T_=np.array([.1,5.35,9.])+EMD[:420]*[3.4,1.8,1];w=u[:,None]**1.7;a=P_+(T_-P_)*w;w2=np.maximum(u-.06,0)[:,None]**1.7;b=P_+(T_-P_)*w2;f=np.sin(np.pi*np.clip(u,0,1))**.6;draw(B,a.astype(np.float32),LI*(1.3*g*f)[:,None],.008+.007*u,C,Q0=b.astype(np.float32),maxr=5);draw(B,VOL[:9000],LI*(.035*g),.007,C,maxr=5)
# ---------- textos
LC=(.74,1.,.42);OC_=(1.,.76,.36);BC=(.50,.78,1.);RC=(1.,.50,.72)
def hud8(c,t):
    def tag(k,v,a,col=LC,sz=66,x0=110,w0=860):
        if a>0:panel(c,x0,185,w0,205,a);label(c,k,248,a,col,36,4);txt(c,v,540,348,sz,(1,1,1),a)
    if t<3.0:
        o=1-ss(2.7,3.0,t);z=1+.02*t;c.save();c.translate(540,1400);c.scale(z,z);txt(c,'O QUE ACABOU DE',0,-46,88,(1,1,1),o);txt(c,'ATRAVESSAR',0,74,128,LC,o*(.45+.55*ss(1.2,1.35,t)));txt(c,'O SEU CORPO?',0,190,104,(1,1,1),o*(.45+.55*ss(1.9,2.05,t)));c.restore()
    a=win(t,3.35,5.75,.25,.3)
    if a>0:tag('NEUTRINOS ATRAVÉS DE VOCÊ',f'{int(100*ss(3.35,4.5,t)+.01)} TRILHÕES' if t<5.05 else '100 TRI / SEGUNDO',a,LC,86)
    tag('A PARTÍCULA','NEUTRINO',win(t,6.0,7.25,.25,.2),LC,92);tag('CARGA ELÉTRICA','ZERO',win(t,7.3,8.75,.2,.2),LC,92);tag('MASSA','QUASE ZERO',win(t,8.8,9.85,.2,.25),LC,86)
    tag('ONDE NASCEM','CENTRO DO SOL',win(t,10.3,11.7,.25,.3),OC_,80)
    a=win(t,12.0,14.0,.3,.3)
    if a>0:tag('DO SOL ATÉ A TERRA',f'{int(8*ss(12.05,12.75,t)+.01)} MINUTOS',a,OC_,88)
    a=win(t,15.95,18.4,.3,.3)
    if a>0:label(c,'VOCÊ, À NOITE',300,a,LC,46,6);label(c,'O SOL, DO OUTRO LADO',1262,a,OC_,36,4)
    a=win(t,22.2,25.75,.3,.35);tag('MURO DE CHUMBO','1 ANO-LUZ' if t<23.35 else '9,5 TRILHÕES DE KM',a,BC,96 if t<23.35 else 70)
    
    a=win(t,26.6,28.5,.25,.3);txt(c,'INVISÍVEL',540,320,120,LC,a)
    tag('SUPER-KAMIOKANDE, JAPÃO','50 MIL TONELADAS' if t>30.3 else 'TANQUE SUBTERRÂNEO',win(t,28.9,32.3,.3,.3),OC_,62)
    a=win(t,32.5,34.5,.25,.3)
    if a>0:txt(c,f'{int(100*ss(32.6,34.,t)+.01)*10:,} m'.replace(',','.'),540,225,120,LC,a);label(c,'SUPER-K',1212,a,OC_,38,4)
    a=win(t,35.0,39.9,.3,.35)
    if a>0:tag('NEUTRINOS DO SOL FLAGRADOS','≈ 15 POR DIA' if t>36.2 else 'POR DIA: ?',a,BC,88)
    a=win(t,40.5,42.6,.25,.3);txt(c,'1987',540,350,210,RC,a)
    tag('SUPERNOVA 1987A','A MAIS DE 160 MIL ANOS-LUZ',win(t,43.2,45.05,.25,.25),RC,50)
    a=win(t,46.3,47.95,.25,.25);txt(c,'23 DE FEVEREIRO DE 1987',540,300,58,LC,a)
    a=win(t,48.0,50.45,.2,.25)
    if a>0:txt(c,f'{int(min(25,max(1,(t-47.95)/.036+1)))}',540,350,190,(1,1,1),a);label(c,'DETECTADOS NO MUNDO TODO',1262,a,BC,38,3)
    a=win(t,54.6,57.6,.3,.3);tag('POTÁSSIO-40 DO SEU CORPO','MILHARES / SEGUNDO' if t>55.8 else 'SEUS NEUTRINOS',a,OC_,72)
    a=win(t,58.4,60.3,.25,.3);txt(c,'QUASE 300 MIL KM/S',540,300,72,LC,a)
    a=win(t,60.7,62.2,.25,.3);txt(c,'VOCÊ, CRIANÇA',540,290,74,OC_,a)
    a=win(t,62.9,64.7,.3,.35)
    if a>0:
        C,_=camO(t)
        for p,_,n,d,_ in EST:x,y,_,_=at(C,p);x=min(max(x,235),845);txt(c,n,x,y+100,38,(1,1,1),a);txt(c,d,x,y+146,32,LC,a,LB)
r.FL=[(TSN,.20)];r.SH=[(3.4,8),(TSN,16),(36.35,6),(37.6,6),(38.55,8),(48.9,6),(52.95,8)]
def frame8(t):
    B=np.zeros((H,W,3),np.float32)
    if t<6.2:sA8(B,t,1-ss(5.7,6.15,t))
    for a,b,f in((5.7,10.1,sB8),(9.6,14.4,sC8),(13.9,19.2,sD8),(18.7,21.2,sE8),(20.8,26.1,sF8),(25.6,28.8,sG8),(28.3,32.7,sH8),(32.2,34.8,sI8),(34.3,40.4,sJ8),(39.8,45.4,sK8),(44.9,48.2,sL8),(47.7,50.7,sM8),(50.2,60.6,sN8),(60.1,64.9,sO8),(64.3,END,sP8)):
        if a<t<b:f(B,t)
    if t>END-.75:sA8(B,t-END,ss(END-.7,END-.05,t))
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.30+cv2.GaussianBlur(q,(0,0),7)*.22+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.24
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=np.empty((H,W,3),np.float32);bg[:]=(.010,.008,.028)
    fl=sum(a*math.exp(-(t-s)*7) for s,a in r.FL if 0<=t-s<1);k=sum(a*math.exp(-(t-s)*7) for s,a in r.SH if 0<=t-s<1)
    out=np.zeros((H,W,4),np.uint8);r.L.finish(P(f32(B)),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud8(c,t);r.caption(c,t);s.flush();return out
if __name__=='__main__':
    r.frame=frame8
    if sys.argv[1]=='s':
        import time;ims=[];tm=[]
        for x in map(float,sys.argv[3:]):z=time.time();o=frame8(x)[...,:3];tm.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        while len(ims)%7:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]));print(max(tm),sum(tm)/len(tm))
    else:
        os.makedirs('../neutrino/seg',exist_ok=True)
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../neutrino/seg/{i:02d}')
        print('done')
