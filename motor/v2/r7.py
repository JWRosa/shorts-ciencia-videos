# Video 7: e se fosse uma bomba atomica? Uso: python3 r7.py s <png> <tempos> | r <trechos>
import sys
from r3 import *
import r,t7
r.CAP=t7.CAP;END=t7.END;NF=t7.NF
Z7=np.random.default_rng(77);EMB=np.array([1.,.42,.12]);ASH=np.array([.50,.52,.58]);AZ=np.array([.30,.50,.85]);LAN=np.array([1.,.58,.20])
RGH=RG[:,[0,2,1]]
# ---------- mapa real (Natural Earth)
_z=np.load('../havana/mapa.npz');MK=np.unpackbits(_z['m'],axis=1)[:int(_z['h']),:int(_z['w'])];_y,_x=np.nonzero(MK);_i=Z7.choice(len(_x),75000)
def geo(lon,lat):return np.stack([(np.asarray(lon)+79.6)*math.cos(math.radians(22)),0*np.asarray(lon),(np.asarray(lat)-22.)],-1).astype(np.float32)
def _gx(x,y):return geo(-86+(x+Z7.random(len(x)))/160,28-(y+Z7.random(len(y)))/160)
MPQ=_gx(_x[_i],_y[_i]);_e=cv2.morphologyEx(MK,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8));_ey,_ex=np.nonzero(_e);MEQ=_gx(_ex,_ey)
_lab,_st=cv2.connectedComponents(MK)[1],0;_cid=_lab[int((28-22.3)*160),int((86-79.6)*160)] or _lab[int((28-22.9)*160),int((86-81.8)*160)]
CUB=_lab[_y[_i],_x[_i]]==_cid;CUE=cv2.dilate((_lab==_cid).astype(np.uint8),np.ones((3,3),np.uint8))[_ey,_ex]>0
HAV=geo(-82.34,23.14)
def camB(t):k=ss(4.6,7.0,t);z=ss(10.8,14.0,t);tg=lerp(np.array([0,0,.9]),HAV+[.35,0,.35],k);d=lerp(17.5,7.2,k)+1.2*z;return cam(tg+np.array([.12*math.sin(t*.3)*d*.3,d*.86,-d*.50]),tg,0,1350)
def mapa(B,C,g,t,warm=0.):
    x,z=np.meshgrid(np.arange(-12,12.1,.5),np.arange(-7,9.1,.5));q=np.stack([x.ravel(),0*x.ravel()-.01,z.ravel()],1);draw(B,q,np.array([.18,.30,.55])*(.55*g),.018,C,maxr=4)
    cu=lerp(np.array([.30,.85,1.]),np.array([1.,.66,.34]),warm);draw(B,MPQ,np.where(CUB[:,None],cu*.20,AZ*.13)*g,.013,C,maxr=6);draw(B,MEQ,np.where(CUE[:,None],cu*.55,AZ*.30)*g,.010,C,maxr=4)
def sB7(B,t):
    g=win(t,2.35,14.2,.45,.5)
    if g<=0:return
    C=camB(t);mapa(B,C,g,t);e=ss(3.2,3.7,t)*g;x,y,_,k=at(C,HAV)
    if e>0:
        for j in range(3):
            u=(t*.55+j/3)%1;draw(B,RGH*(.08+.62*u)+HAV,EMB*(1.1*e*(1-u)**1.5),.016,C,maxr=6)
        s=np.linspace(0,1,260)[:,None];draw(B,HAV+s*np.array([0,1.15,0],np.float32),EMB*(.9*e*(1-s)**1.2),.018,C,maxr=7);glow(B,x,y,13+3*math.sin(t*6),EMB,1.2*e)
# ---------- cidade ficticia de particulas
def cidade(seed,hs,n=30,dens=1.):
    R_=np.random.default_rng(seed);Q=[];W_=[];D=[]
    for i in range(-n//2,n//2):
        for j in range(-n//2,n//2):
            x=i*.55+.27+R_.normal()*.03;z=j*.55+.27+R_.normal()*.03;rv=.9*math.sin(z*.35)+.2
            if abs(x-rv)<.62 or R_.random()<.05:continue
            w=.15+.07*R_.random();d=.15+.07*R_.random();h=hs*(.22+.9*R_.random()**2.2*math.exp(-math.hypot(x,z)/5.5)+.12*R_.random());m=int((70+190*h)*dens)
            f=R_.integers(0,4,m);u=R_.random(m)*2-1;v=R_.random(m);p=np.stack([np.where(f<2,(f*2-1)*w,u*w),v*h,np.where(f<2,u*d,((f-2)*2-1)*d)],1);tp=np.stack([(R_.random(m//5)*2-1)*w,0*np.zeros(m//5)+h,(R_.random(m//5)*2-1)*d],1)
            e=np.linspace(0,1,14);ed=np.concatenate([np.stack([0*e+sx*w,e*h,0*e+sz*d],1) for sx in(-1,1) for sz in(-1,1)]);nw=int(5+34*h);wf=R_.integers(0,4,nw);wu=np.round((R_.random(nw)*2-1)*2.4)/3;wv=(np.floor(R_.random(nw)*max(1,h/.075))+.6)*.075;wn=np.stack([np.where(wf<2,(wf*2-1)*w*1.02,wu*w),np.minimum(wv,h*.96),np.where(wf<2,wu*d,((wf-2)*2-1)*d*1.02)],1)
            a=np.concatenate([p,tp,ed,wn])+[x,0,z];Q.append(a);W_.append(np.r_[np.zeros(len(p)+len(tp)),np.full(len(ed),2),np.ones(nw)]);D.append(np.full(len(a),R_.random()))
    return np.concatenate(Q).astype(np.float32),np.concatenate(W_),np.concatenate(D)
def skyline():
    R_=np.random.default_rng(12);Q=[];K=[];D=[]
    for row in range(5):
        x=-8.
        while x<8:
            w=.16+.20*R_.random();hh=(.35+2.5*R_.random()**1.6*math.exp(-((x-.6)/3.0)**2)+.5*R_.random())*(.62+.14*row);z=.3+row*.75+.2*R_.random();b=R_.random()
            m=int(120+170*hh);u=R_.random(m)*2-1;v=R_.random(m);Q.append(np.stack([x+u*w,v*hh,z+0*u],1));K.append(np.zeros(m))
            e=np.linspace(0,1,int(16+26*hh));Q.append(np.concatenate([np.stack([x+sx*w+0*e,e*hh,z+0*e],1) for sx in(-1,1)]+[np.stack([x+(e*2-1)*w,hh+0*e,z+0*e],1)]));K.append(np.full(len(e)*3,2.))
            nx=max(2,int(w/.055));ny=max(2,int(hh/.085));gx_,gy_=np.meshgrid((np.arange(nx)+.5)/nx*2-1,(np.arange(ny)+.6)/ny);k=R_.random(gx_.size)<.42;Q.append(np.stack([x+gx_.ravel()[k]*w*.86,gy_.ravel()[k]*hh*.96,z-.01+0*gx_.ravel()[k]],1));K.append(np.ones(k.sum()));D.append(np.full(m+len(e)*3+k.sum(),b))
            x+=w*2+.05+.25*R_.random()**2
    q=np.concatenate(Q).astype(np.float32);k=np.concatenate(K);d=np.concatenate(D);return q,k,d
C1=skyline();_vis=np.ones(len(C1[0]),bool)
_im=np.full((400,1700),99.,np.float32)   # so o predio da frente aparece
_X=((C1[0][:,0]+8.5)*100).astype(int);_Y=np.clip((C1[0][:,1]*100).astype(int),0,399)
_o1=(C1[1]==0);np.minimum.at(_im,(_Y[_o1],np.clip(_X[_o1],0,1699)),C1[0][_o1,2]);_im=cv2.erode(_im,np.ones((13,13),np.uint8));_vis=C1[0][:,2]<=_im[_Y,np.clip(_X,0,1699)]+.12
C1=tuple(a[_vis] for a in C1)
C2_=cidade(9,.62,34)
GQ7=np.stack([(Z7.random(26000)*2-1)*10,0*Z7.random(26000),(Z7.random(26000)*2-1)*10],1).astype(np.float32);GRV=np.abs(GQ7[:,0]-(.9*np.sin(GQ7[:,2]*.35)+.2))<.55
def citycol(K,t,lit=1.,base=AZ,dawn=0.):
    q,w,d=K;tw=.75+.25*np.sin(t*2+d*90+q[:,1]*40);on=(np.sin(d*999+q[:,1]*61+q[:,0]*47)>-.35);c=np.where((w==1)[:,None],LAN*1.35*(tw*on*lit)[:,None],np.where((w==2)[:,None],base*.34,base*.15));return c+np.array([1.,.52,.36])*(dawn*.16*(w!=1)*(.4+q[:,1]))[:,None]
def ceu(B,g,y0,c1,c2,h=700):
    y=np.arange(H,dtype=np.float32);u=np.clip((y0-y)/h,0,1);v=np.array(c1)*np.exp(-u/.16)[:,None]+np.array(c2)*np.exp(-u/.55)[:,None];v[y>y0]*=np.exp(-(y[y>y0]-y0)/60)[:,None]*.6;B+=(v[:,None,:]*g).astype(np.float32)
def camA7(t):return cam((.6*math.sin(t*.16-.2),1.25,-8.4+.13*t),(0,1.05,0),0,1250)
def sA7(B,t,g,dawn=0.):
    if g<=0:return
    C=camA7(t);hz=at(C,(0,0,4))[1];sky(B,C,g*(1-.7*dawn)*1.3,t);ceu(B,g,hz,lerp(np.array([.10,.13,.32]),np.array([1.,.46,.20])*.70,dawn),lerp(np.array([.03,.045,.14]),np.array([.32,.20,.42])*.62,dawn),900)
    q=C1[0];c=citycol(C1,t,1-.25*dawn,dawn=dawn)*g;draw(B,q,c*1.15,.0135,C,maxr=5)
    m=q*np.array([1,-.8,1],np.float32);m[:,0]+=.035*np.sin(q[:,1]*34+t*3.1);m[:,2]=.1;draw(B,m,c*.42*(.55+.45*np.sin(q[:,1]*27-t*2.2))[:,None],.017,C,maxr=6)
# ---------- Hiroshima
T0=19.35;R7=Z7.random(len(C2_[0])).astype(np.float32);J7=Z7.normal(size=(len(C2_[0]),3)).astype(np.float32);DD=np.hypot(C2_[0][:,0],C2_[0][:,2]);TA7=23.55+DD*.20
SMQ=Z7.random((16000,3))
def sC7(B,t):
    g=win(t,13.8,26.2,.5,.45)
    if g<=0:return
    k=ss(13.8,26,t);C=cam((1.3*math.sin((t-19)*.07),3.4+.5*k,-10.4+.5*k),(0,1.5,0),0,1220);hz=at(C,(0,0,9.3))[1];h=math.exp(-max(t-T0,0)*1.1)*(t>T0);hot=ss(T0,T0+.4,t)*(1-ss(24,26.5,t)*.45);q,w,d=C2_
    sky(B,C,g*(1-hot),t);ceu(B,g,hz,lerp(np.array([.10,.13,.26]),np.array([.75,.24,.07]),hot)+np.array([1.,.8,.6])*1.2*h,lerp(np.array([.03,.05,.12]),np.array([.22,.06,.05]),hot)+np.array([1.,.8,.6])*.8*h)
    a=np.clip((t-TA7)/1.0,0,1);a=1-(1-a)**2;dirr=q*[1,0,1]/(DD[:,None]+.3);p=q+(dirr*(.55+.8*R7[:,None])+J7*[.12,.0,.12])*a[:,None];up=np.maximum(np.sin(np.pi*np.clip((t-TA7)/1.6,0,1)),0);p[:,1]=q[:,1]*(1-a*(.80+.2*R7))+up*R7*.45
    c=citycol(C2_,t,1-ss(T0,T0+.3,t),np.array([.42,.50,.66]));hc=np.exp(-DD/4.5)*hot*(.55+.45*np.sin(t*9+d*70+q[:,1]*20));c=c+(EMB*(.36*hc)[:,None])+np.array([1.,.85,.65])*(h*.5*np.exp(-DD/7))[:,None];fr_=np.exp(-((t-TA7)/.16)**2);c=c*(1-.55*a[:,None])+np.array([1.,.75,.5])*(fr_*.7)[:,None]
    draw(B,p.astype(np.float32),c*g,.0125,C,maxr=5,near=.4,fog=(11,9));draw(B,GQ7*1.1,(np.where(GRV[:,None],AZ*.25,AZ*.08)+EMB*(.10*hot))*g,.013,C,maxr=4,near=.4,fog=(11,9))
    R_=(t-23.55)/.20
    if 0<R_<13:
        for dr,m in((0,1.),(-.18,.5),(-.4,.25)):
            if R_+dr>0:th=np.linspace(0,6.283,2600);rr_=R_+dr;draw(B,np.stack([rr_*np.cos(th),.10+.16*np.abs(np.sin(th*41+t*9)),rr_*np.sin(th)],1),np.array([1.,.86,.7])*(.75*m*g),.02,C,maxr=7,near=.4)
    if t>T0:   # clarao e fumaca
        x,y,_,_=at(C,(0,3.0,0));f=math.exp(-(t-T0)*1.0);glow(B,x,y,60+190*(1-math.exp(-(t-T0)*3)),np.array([1.,.82,.58]),(1.5*f+.10)*g*(1-ss(21.5,24,t)))
        s=ss(20.4,25.5,t);n=16000;v=SMQ[:,0];yy=.1+4.6*s*v;rad=(.22+.35*v+1.5*np.clip((v-.72)/.28,0,1)**.7*s)*np.sqrt(SMQ[:,1]);an=SMQ[:,2]*6.283+t*.5+v*4;p=np.stack([rad*np.cos(an)+.12*np.sin(v*14+t),yy+.25*np.sin(an*3)*(v>.72),rad*np.sin(an)],1);draw(B,p,lerp(EMB*.8,ASH*.55,np.clip(v*1.3-.2*(1-s),0,1)[:,None])*(.24*g*s),.022,C,maxr=7)
# ---------- tamanho real da area, vista de cima
PMAR=geo(-83.6,20.5)   # ponto no mar do Caribe, longe da ilha: so comparacao de escala
def camM(t):
    k=ss(27.05,28.0,t);d=math.exp(lerp(math.log(17.5),math.log(.0706),k));tg=lerp(np.array([0,0,.4],float),PMAR.astype(float),1-(1-ss(26.9,27.6,t))**2);return cam(tg+np.array([0,d*.97,-d*.24]),tg,0,1350)
def circM(C):
    q=(RGH*(2/111.2)+PMAR).astype(np.float32);x,y,z,k=proj(q,C);return x,y
def sM7(B,t):
    g=win(t,25.85,28.15,.45,.35)
    if g<=0:return
    C=camM(t);mapa(B,C,g*(1-ss(27.3,27.7,t)),t);x,y=circM(C);dots(B,x,y,x,y,lerp(1.6,3.2,ss(27.2,27.9,t)),np.tile(EMB*(.95*g),(len(x),1)))
def sD7(B,t):
    g=win(t,27.75,33.1,.35,.5)
    if g<=0:return
    s_=172.;q,w,d=C2_;a=.05*(t-26);Q=rotY(q,a);rad=2.;dist=np.hypot(Q[:,0],Q[:,2]);x=CX+Q[:,0]*s_;y=CY-Q[:,2]*s_;ins=dist<rad;c=np.where(ins[:,None],ASH*(.10+.05*d[:,None])+EMB*(.16*np.maximum(np.sin(d*80+t*4),0)**6)[:,None],citycol(C2_,t,1.)*.62);jx=np.where(ins,J7[:,0]*7,0);jy=np.where(ins,J7[:,2]*7,0);fy=np.clip((1560-y)/260,0,1);ok=y<1560;c=c*fy[:,None];dots(B,(x+jx)[ok],(y+jy)[ok],(x+jx)[ok],(y+jy)[ok],1.5,(c*g)[ok])
    R_=rad*s_
    for m,al in((1,1.),(1.012,.4)):px,py=CX+RG[:,0]*R_*m,CY+RG[:,1]*R_*m;dots(B,px,py,px,py,3.2,np.tile(EMB*(.95*g*al),(len(RG),1)))
    glow(B,CX,CY,8,WH,1.1*g);k=cl((t-29.5)/2.6)
    s=np.linspace(0,1,120);xx=CX+344*s;v=(s<=max(k,ss(27.0,27.6,t)*0))*1.;dots(B,xx,0*xx+CY,xx,0*xx+CY,3.4,np.array([.35,.9,1.])*(.9*g*v)[:,None])
    if t>29.4:glow(B,CX+344*k,CY+5*math.sin(t*14)*(k<1),11,np.array([.45,.92,1.]),1.4*g)
# ---------- radiacao: helice que se quebra
_u=np.linspace(-1,1,5200);HX=[np.stack([.62*np.cos(_u*13+p),_u*2.45,.62*np.sin(_u*13+p)],1)+Z7.normal(size=(5200,3))*.035 for p in(0,2.4)]
_b=np.concatenate([np.linspace(HX0,HX1,60) for HX0,HX1 in((np.array([.62*math.cos(v*13),v*2.45,.62*math.sin(v*13)]),np.array([.62*math.cos(v*13+2.4),v*2.45,.62*math.sin(v*13+2.4)])) for v in np.linspace(-.98,.98,44))]);HLX=np.concatenate(HX+[_b]).astype(np.float32);HLK=np.r_[np.zeros(10400),np.ones(len(_b))];HJ=Z7.normal(size=HLX.shape).astype(np.float32)
RY7=Z7.random((90,4))
def sE7(B,t):
    g=win(t,32.7,37.5,.5,.5)
    if g<=0:return
    C=cam((0,.25,-8.2),(0,.25,0),.32,1300);br=np.zeros(len(HLX))
    for i,(y,s) in enumerate(((.3,34.7),(-1.1,35.3),(1.3,35.8),(-.4,36.3),(2.0,36.6))):br=np.maximum(br,np.exp(-((HLX[:,1]-y)/.30)**2)*ss(s,s+.8,t))
    q=rotY(HLX,t*.55)+HJ*(br*.42)[:,None]+np.array([0,-.35,0])*(br**2)[:,None];c=np.where((HLK==1)[:,None],np.array([.35,.60,.95])*.38,np.array([.55,.80,1.])*.42);draw(B,q,lerp(c,np.array([1.,.25,.55])*.6,br[:,None])*g,.017,C,maxr=7);draw(B,DUST,VI*(.3*g),.008,C,focus=6,coc=.05,maxr=8)
    for a,b,d,e in RY7:
        u=((t-32.7)*(.9+.7*d)+a)%1.25;x=-120+1350*u;y=250+1050*b+(x-540)*.35;s=np.linspace(0,1,46);px=x-150*s;py=y-52*s+9*np.sin(s*26-t*30);dots(B,px,py,px,py,1.7,np.array([.75,.35,1.])*(.55*g*(1-s)**1.4*ss(33.4,34.4,t))[:,None])
# ---------- 140 lanternas: cada uma, mil pessoas
_o=np.array([((i%10)-4.5+.42*Z7.normal()*.6,(i//10)+.5*Z7.random()) for i in range(140)]);LP=np.stack([_o[:,0]*.78,0*_o[:,0],_o[:,1]*1.0-1.2],1);LO=Z7.permutation(140)
_l=box(-.13,.13,.02,.36,-.13,.13,240).astype(np.float32);WQ=np.stack([(Z7.random(30000)*2-1)*9,0*Z7.random(30000),Z7.random(30000)*22-3],1).astype(np.float32)
def sF7(B,t):
    g=win(t,37.05,42.1,.55,.6)
    if g<=0:return
    C=cam((.25*math.sin(t*.3),2.9,-5.4),(0,.15,4.2),0,1180);on=np.clip((37.4+LO/140*3.0-t)/-.35,0,1);dr=.16*(t-37)
    sh=np.zeros(len(WQ));P_=LP+np.stack([.05*np.sin(t+LO),0*LO,dr+0*LO],1)
    for i in range(140):
        if on[i]<=0:continue
        fl=.85+.15*math.sin(t*7+i*3);y=.02*math.sin(t*1.6+i);q=rotY(_l,LO[i]*.3+.1*math.sin(t+i))+np.array([P_[i,0],y,P_[i,2]],np.float32);draw(B,q,LAN*(.55*g*on[i]*fl)*(.45+1.6*np.exp(-((_l[:,1:2]-.12)/.14)**2)),.0155,C,maxr=7);sh+=np.exp(-((WQ[:,0]-P_[i,0])/.17)**2-((WQ[:,2]-P_[i,2]+.45)/.65)**2)*on[i]
    rp=.5+.5*np.sin(WQ[:,2]*11+t*2.2+np.sin(WQ[:,0]*4));draw(B,WQ,(AZ*.10*rp[:,None]+LAN*(np.minimum(sh,1.2)*.42*rp)[:,None])*g,.016,C,maxr=5,fog=(9,9));sky(B,C,g*.7,t)
# ---------- 12.187 pontos: um por ogiva
_k=np.arange(12187)+.5;_ph=np.arccos(1-2*_k/12187);_th=_k*2.399963;OG=np.stack([np.cos(_th)*np.sin(_ph),np.cos(_ph),np.sin(_th)*np.sin(_ph)],1).astype(np.float32);OR=Z7.random(12187)
def sG7(B,t):
    g=win(t,41.6,48.3,.55,.5)
    if g<=0:return
    C=cam((0,.4,-5.2+.25*ss(42,48,t)),(0,0,0),.2,1300);sky(B,C,g*.6,t);k=np.clip((t-41.9-OR*1.7)/.3,0,1);e=ss(45.4,46.9,t)*(OR<.55);q=rotY(OG,t*.22)*(1.42+.02*np.sin(t*2+OR*50))[:,None];vis=np.clip(-q[:,2]*.6+.55,.10,1);pop=np.exp(-((t-42.05-OR*1.7)/.25)**2)
    draw(B,q,(lerp(np.array([1.,.45,.20]),np.array([1.,.20,.16]),e[:,None])*(.52+.12*e*(.6+.4*np.sin(t*6+OR*30)))[:,None]+WH*(pop*.8)[:,None])*(vis*k*g)[:,None],.0085*(1+.75*e),C,maxr=9)
# ---------- 1962
def sH7(B,t):
    g=win(t,47.95,51.75,.5,.5)
    if g<=0:return
    k=ss(48,51.8,t);C=cam((.4*math.sin(t*.4),17.0-2.2*k,-9.6+1.4*k),(0,0,.4),0,1350);mapa(B,C,g*.95,t,1.);c0=geo(-78.8,21.6)
    for j in range(4):u=(t*.22+j/4)%1;draw(B,RGH*(1.5+7.5*u)+c0,np.array([1.,.45,.22])*(.55*g*np.sin(np.pi*u)),.022,C,maxr=5)
_sub=chain([(-2.7,0,0),(-2.1,0,0),(1.5,0,0),(2.75,.05,0)],[.20,.36,.36,.07])+[((-.45,.42,0),(.15,.42,0),.15,.15),((-.40,.72,0),(.08,.72,0),.13,.12)]
SBQ7,SBN7=cached('../havana/sub',lambda:surface(_sub,26000,22.));_t=[((-2.45,-.05,0),(-1.55,-.05,0),.075,.07)];TPQ,TPN=cached('../havana/torp',lambda:surface(_t,3200,30.))
SEA=(Z7.random((9000,3))*2-1).astype(np.float32)*np.array([6,8,5],np.float32)
def sI7(B,t):
    g=win(t,51.3,65.6,.55,.65)
    if g<=0:return
    up=ss(63.4,65.6,t);calm=ss(60.9,63.6,t);k=ss(51.3,63,t);C=cam((1.7*math.sin(-.35+.05*(t-51)),.75+.2*k,-9.4+1.1*k),(0,.15,0),0,1300)
    ceu(B,g*(.55+.55*up),1920,(0,0,0),(0,0,0));y=np.arange(H,dtype=np.float32);B+=((np.array([.03,.16,.24])*np.exp(-y/620)[:,None]*(1.1+.9*calm))[:,None,:]*g).astype(np.float32)
    for i in range(9):   # feixes de luz da superficie
        x0=90+i*115+30*math.sin(t*.3+i*2);n=900;u=Z7.random(n);x=x0+(u-.0)*140*math.sin(i*1.7)+Z7.normal(size=n)*(9+26*u);dots(B,x,u*900,x,u*900+9,1.5,np.array([.35,.80,.95])*(.10*g*(1-u)**1.5*(.5+.5*math.sin(t*.7+i*1.3))*(.5+calm))[:,None])
    f=SEA.copy();f[:,1]=(f[:,1]+t*.12+8)%16-8;draw(B,f,np.array([.4,.75,.85])*(.25*g),.011,C,focus=8,coc=.05,maxr=9)
    o=np.array([0,.12*math.sin(t*.7)+2.0*up**2,0],np.float32);shk=sum(math.exp(-(t-s)*5)*(t>s) for s in(55.9,56.8,58.3,59.6));o=o+np.array([0,.05*shk*math.sin(t*60),0],np.float32);C_=(C[0],C[1]-o,C[2]);sh=shade(SBQ7,SBN7,C_,.9,(.1,1,-.3))
    draw(B,SBQ7+o,(np.array([.42,.66,.78])*sh[:,None]*.55+np.array([1.,.12,.10])*(.10*(1-calm)*(t>56)*(.5+.5*math.sin(t*5))*np.exp(-np.abs(SBQ7[:,0]+.2)/1.2))[:,None])*g,.0125,C,maxr=6)
    e=ss(57.3,57.9,t)*(1-ss(63.6,64.9,t));cc=lerp(EMB*1.2,np.array([.35,.8,1.]),calm)
    if e>0:draw(B,TPQ+o,cc*(.34*g*e*(.75+.25*math.sin(t*(7-5*calm)))),.012,C,maxr=7);x,y_,_,_=at(C,np.array([-2.0,-.05,0])+o);glow(B,x,y_,34,cc,.22*g*e)
    for s,x0 in((55.4,-1.9),(56.3,2.1),(57.8,-.9),(59.1,1.4)):   # cargas de sinalizacao
        a=t-s-.5
        if -.5<a<0:q=np.array([[x0,3.6+a*-1.0-1.4*(a+.5),.6]]);draw(B,q,WH*1.2*g,.05,C)
        if 0<a<1.6:
            for m in(1,.86):v=sph(420)*(.15+1.9*a**.6)*m;draw(B,v*[1,1,.4]+[x0,1.85,.6],np.array([.7,.92,1.])*(.45*g*(1-a/1.6)**2),.016,C,maxr=6)
    s=win(t,60.7,63.4,.4,.5)*g   # a calma: uma luz azul na torre
    if s>0:
        x,y_,_,_=at(C,np.array([-.15,.62,0])+o);glow(B,x,y_,15,np.array([.45,.9,1.]),1.1*s)
        for j in range(3):u=((t-60.8)*.45+j/3)%1;R_=20+420*u;px,py=x+RG[:,0]*R_,y_+RG[:,1]*R_;dots(B,px,py,px,py,2.2,np.tile(np.array([.35,.85,1.])*(.40*s*(1-u)**1.5),(len(RG),1)))
# ---------- cidade intacta, amanhecer
def sJ7(B,t):
    g=ss(65.0,65.9,t)*(1-ss(END-.7,END-.05,t))
    if g<=0:return
    d=ss(66,73,t);sA7(B,t-65,g,d);k=ss(68.4,74.5,t)
    if t>68.4:
        C=camA7(t-65);p=np.array([.15*math.sin(t*.7)-.5,.15+2.3*k,-2.6],np.float32);q=rotY(_l,t*.4)*1.25+p;e=ss(68.4,69.2,t)*g;draw(B,q,LAN*(.7*e)*(.45+1.6*np.exp(-((_l[:,1:2]-.12)/.14)**2)),.0155,C,maxr=8);x,y,_,_=at(C,p+[0,.2,0]);glow(B,x,y,40,LAN,.28*e)
# ---------- textos
OC_=(1.,.60,.28);RC=(1.,.38,.34);BC=(.50,.88,1.)
def hud7(c,t):
    def tag(k,v,a,col=OC_,sz=66,x0=110,w0=860):
        if a>0:panel(c,x0,185,w0,205,a);label(c,k,248,a,col,36,3);txt(c,v,540,348,sz,(1,1,1),a)
    if t<2.45:
        o=1-ss(2.15,2.45,t);z=1+.02*t;c.save();c.translate(540,1330);c.scale(z,z);txt(c,'E SE FOSSE',0,-40,104,(1,1,1),o);txt(c,'UMA BOMBA',0,80,128,OC_,o*(.45+.55*ss(.75,.9,t)));txt(c,'ATÔMICA?',0,212,140,OC_,o*(.45+.55*ss(1.2,1.35,t)));c.restore()
    tag('ATAQUE DOS EUA A CUBA','28 DE DEZEMBRO DE 2026',win(t,2.9,7.9,.35,.3),OC_,58)
    tag('BOMBAS CONVENCIONAIS','NÃO FOI ATAQUE NUCLEAR',win(t,8.2,13.6,.25,.4),BC,58)
    a=win(t,3.3,13.7,.4,.4)
    if a>0:
        C=camB(t);x,y,_,_=at(C,HAV);u=ss(4.6,7,t);txt(c,'HAVANA',max(x-40,150),y+lerp(-96,120,u),lerp(46,64,u),(1,1,1),a);txt(c,'local do ataque',max(x-40,160),y+lerp(-56,166,u),lerp(30,38,u),OC_,a,LB)
        x,y,_,_=at(C,geo(-78.6,21.55));txt(c,'CUBA',x,y+16,60,(1,1,1),a*.85*(1-ss(5,6.2,t)));x,y,_,_=at(C,geo(-81.3,26.6));txt(c,'FLÓRIDA (EUA)',min(max(x,190),900),y,34,(.72,.82,1),a*.8*(1-ss(5,6.2,t)),LB)
    tag('HIROSHIMA, JAPÃO','6 DE AGOSTO DE 1945',win(t,14.5,18.9,.35,.3),OC_,64)
    a=win(t,21.7,23.4,.2,.3)
    if a>0:txt(c,'+3.000 °C',540,330,130,OC_,a);label(c,'NO CHÃO, PERTO DO CENTRO',395,a,(1,1,1),34,3)
    a=win(t,26.0,28.0,.25,.25);tag('ÁREA DESTRUÍDA EM HIROSHIMA','NA ESCALA DESTE MAPA',a,OC_,58)
    if a>0:
        C=camM(t);b=a*(1-ss(27.05,27.3,t));x,y,_,_=at(C,PMAR);xc,yc,_,_=at(C,geo(-78.6,21.75));txt(c,'CUBA',xc,yc,54,(1,1,1),b)
        if b>.01:c.set_source_rgba(*OC_,b);c.set_line_width(4);c.arc(x,y,24+3*math.sin(t*7),0,7);c.stroke();c.move_to(x,y+27);c.line_to(x,y+70);c.stroke();txt(c,'este pontinho: 4 km',x,y+116,46,OC_,b,LB)
    tag('HIROSHIMA, 1945','TAMANHO REAL DA ÁREA',win(t,28.05,32.7,.25,.4),OC_,60)
    a=win(t,28.1,32.7,.25,.4)
    if a>0:
        k=cl((t-29.5)/2.6);txt(c,'4 KM DE PONTA A PONTA',540,1215,50,OC_,a)
        txt(c,'2 km' if t<29.5 else f'{int(30*k+.01)} min a pé',712,CY-28,44,BC if t>=29.5 else (1,1,1),a,LB)
    a=win(t,34.6,37.1,.3,.4);tag('RADIAÇÃO','MORTES POR SEMANAS',a,(.80,.58,1.),62)
    a=win(t,37.6,41.7,.3,.4)
    if a>0:tag('CADA LANTERNA = MIL PESSOAS','CERCA DE 140 MIL' if t>39.1 else 'ATÉ O FIM DE 1945',a,OC_,72)
    a=win(t,42.0,47.8,.3,.4)
    if a>0:tag('CADA PONTO = UMA OGIVA',f'{int(12187*ss(42.0,43.9,t)):,}'.replace(',','.'),a,OC_,104);label(c,'ESTIMATIVA DO SIPRI, JANEIRO DE 2026',1262,a*ss(43.6,44,t),(.8,.87,1),28,2)
    tag('CRISE DOS MÍSSEIS','OUTUBRO DE 1962',win(t,48.4,51.3,.3,.35),OC_,72)
    tag('SUBMARINO B-59','27 DE OUTUBRO DE 1962',win(t,54.9,59.1,.3,.3),BC,60)
    a=win(t,59.4,62.9,.3,.4)
    if a>0:label(c,'OS RELATOS VARIAM',300,a,(.85,.92,1),42,6)
    a=win(t,63.6,65.2,.25,.3);txt(c,'NÃO DISPAROU',540,320,92,BC,a)
r.FL=[(T0,1.6),(T0+.12,.5)];r.SH=[(T0,6),(24.3,14),(24.9,10),(55.9,8),(56.8,7),(58.3,7),(59.6,6)]
def frame7(t):
    B=np.zeros((H,W,3),np.float32)
    if t<2.9:sA7(B,t,1-ss(2.35,2.85,t))
    for a,b,f in((2.3,14.3,sB7),(13.7,26.3,sC7),(25.8,28.2,sM7),(27.7,33.2,sD7),(32.6,37.6,sE7),(37,42.2,sF7),(41.5,48.4,sG7),(47.9,51.8,sH7),(51.2,65.7,sI7),(64.9,END,sJ7)):
        if a<t<b:f(B,t)
    if t>END-.75:sA7(B,t-END,ss(END-.7,END-.05,t))
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.32+cv2.GaussianBlur(q,(0,0),7)*.22+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.26
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=np.empty((H,W,3),np.float32);bg[:]=(.007,.011,.024)
    fl=sum(a*math.exp(-(t-s)*(3.2 if s==T0 else 9)) for s,a in r.FL if 0<=t-s<2);k=sum(a*math.exp(-(t-s)*7) for s,a in r.SH if 0<=t-s<1)
    out=np.zeros((H,W,4),np.uint8);r.L.finish(P(f32(B)),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud7(c,t);r.caption(c,t);s.flush();return out
if __name__=='__main__':
    r.frame=frame7
    if sys.argv[1]=='s':
        import time;ims=[];tm=[]
        for x in map(float,sys.argv[3:]):z=time.time();o=frame7(x)[...,:3];tm.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        while len(ims)%7:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]));print(max(tm),sum(tm)/len(tm))
    else:
        os.makedirs('../havana/seg',exist_ok=True)
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../havana/seg/{i:02d}')
        print('done')
