import sys
from r3 import *
import r,t4
r.CAP=t4.CAP;END=69.0;NF=2070
Q_=np.random.default_rng(31)
def c4(n,f):return cached('../magos/'+n,f)
# ---------- robed magus facing the camera (-z), holding a gift
robe=[((0,-.06,.02),(0,1.05,.02),.43,.19),((0,1.05,.02),(0,1.34,0),.21,.15),((-.17,1.30,0),(.17,1.30,0),.10,.10),((0,1.60,0),(0,1.68,0),.125,.125),((0,1.50,-.09),(0,1.34,-.14),.085,.045)]
for s in(-1,1):robe+=chain([(s*.20,1.28,0),(s*.27,1.03,-.12),(s*.09,1.04,-.36)],[.095,.095,.075])
MGQ_,MGN_=c4('magus',lambda:surface(robe,24000,17.))
def crownpts(n=900):
    a=Q_.random(n)*6.283;h=.05+.10*np.abs(((a*7/6.283)%1)*2-1);return np.stack([.135*np.cos(a),1.755+Q_.random(n)*h,.135*np.sin(a)],1).astype(np.float32)
_k=MGQ_[:,1]>0;MGQ_=MGQ_[_k];MGN_=MGN_[_k];CRN=crownpts()
capq=[((0,1.74,0),(0,1.84,.02),.128,.10),((0,1.84,.02),(0,1.93,-.06),.10,.055),((0,1.93,-.06),(0,1.90,-.12),.055,.045)]
CPQ,CPN=c4('cap',lambda:surface(capq,4500,24.))
def gift(kind,n=1800):
    if kind==0:p=np.concatenate([box(-.13,.13,-.07,.05,-.09,.09,n),np.stack([(Q_.random(n)-.5)*.26,.05+.07*np.sqrt(np.clip(1-((zz:=(Q_.random(n)*2-1)))**2,0,1)),zz*.09],1)])
    elif kind==1:
        v=sph(n);p=np.concatenate([v*[.10,.07,.10],np.stack([.05*np.cos(a:=Q_.random(n//3)*6.283),-.07-.05*Q_.random(n//3),.05*np.sin(a)],1),v[:n//2]*[.075,.05,.075]*[1,1,1]+[0,.075,0]])
    else:
        h=Q_.random(n*2);a=Q_.random(n*2)*6.283;rad=np.where(h<.6,.09*np.sin(np.pi*np.clip(h/.6*.85+.12,0,1))**.6,.03+.025*(h>.93));p=np.stack([rad*np.cos(a),-.10+h*.28,rad*np.sin(a)],1)
    return p.astype(np.float32)
GF=[gift(i) for i in range(3)];GCOL=[GOLD*1.1,np.array([.75,.85,1.]),np.array([1.,.45,.30])]
def smoke(B,C,p,t,g,s=1.,n=1500,col=WH*.8+VI*.2):
    k=(np.arange(n)*.618+t*.22)%1;a=np.arange(n)*2.399;w=.02+.22*k**1.3;q=np.stack([w*np.cos(a)*.6+.12*np.sin(k*7-t*1.4)*k,k*1.3,w*np.sin(a)*.6+.05*np.cos(k*6+t)*k],1)*s+np.array(p);draw(B,q.astype(np.float32),col*(.30*g*(1-k)**1.4*np.clip(k*8,0,1))[:,None],.011*s,C,maxr=8)
def magus(B,C,pos,col,g,t,crown=1.,cap=0.,gi=None,fly=0.,yaw=0.,dens=1):
    o=np.array(pos,np.float32);q=MGQ_[::dens];n=MGN_[::dens]
    if yaw:q=rotY(q,yaw);n=rotY(n,yaw)
    o=o+[0,.012*math.sin(t*1.6+pos[0]*3),0];o=o.astype(np.float32);C_=(C[0],C[1]-o,C[2]);y=MGQ_[::dens,1];fold=.78+.30*np.sin(np.arctan2(MGQ_[::dens,0],-MGQ_[::dens,2])*13+y*2)*(y<1.2);sk=(y>1.44)[:,None]
    draw(B,q+o,np.where(sk,SK*.85,col)*(shade(q,n,C_,1.05,(.3,.8,-.5))*fold*.50*g*dens**.6)[:,None],.0072,C,maxr=7)
    if crown>.01:
        k=CRN if not yaw else rotY(CRN,yaw);f=fly;p=k+o+np.array([0,f*1.5,0],np.float32)+(jit[:900]*f*.35);draw(B,p,GOLD*(.50*g*crown),.011,C,maxr=8)
    if cap>.01:
        a,b=(CPQ,CPN) if not yaw else (rotY(CPQ,yaw),rotY(CPN,yaw));draw(B,a+o,np.array([1.,.28,.25])*(shade(a,b,C_,1.,(.3,.8,-.5))*.42*g*cap)[:,None],.008,C,maxr=7)
    if gi is not None:
        p=GF[gi]+np.array([0,1.12,-.42],np.float32);p=rotY(p,yaw) if yaw else p;draw(B,p+o,GCOL[gi]*((.10 if gi==1 else .17)*g),.0075,C,maxr=7)
        if gi==1:smoke(B,C,(o[0],o[1]+1.25,o[2]-.42),t,g*.8,.55,500)
MC=[CY_*.75+WH*.08,PK*.80+VI*.25,GOLD*.8+PK*.08]
# ---------- A hook
def sA4(B,u,g,t):
    C=cam((.9*math.sin(u*.18),1.35,-5.7+.10*u),(0,1.48,0),0,1300);sky(B,C,g,u);dunes(B,C,g);star(B,CX,335,50,g*.9,u)
    two=ss(1.75,2.1,u)*(1-ss(2.75,3.0,u));fl=ss(3.1,3.9,u)
    for i,x in enumerate((-1.02,0,1.02)):magus(B,C,(x,0,.25*(i==1)),MC[i],g,u,1-fl,0,i,fl,-.18*x)
    if two>0: # ghosts: more than three
        for i,x in enumerate((-2.0,-1.5,-.5,.5,1.5,2.0)):magus(B,C,(x,0,1.5),MC[i%3]*.8,g*two*.55,u,1,0,None,0,-.15*x,3)
# ---------- B the book
def bookpts():
    q=[];c=[]
    for s in(-1,1):
        n=15000;x=Q_.random(n);z=Q_.random(n)*2-1;y=.20*np.sin(np.pi*x**.75)*(1-x*.45);q.append(np.stack([s*x*1.35,y,z*.95],1));ln=(np.floor((z+1)*9.5)%1.0==0);row=((z+1)*9.5)%1;col2=(np.abs(x-.52)<.38)&(row<.42)&(np.abs(z)<.82)&(np.sin(x*140+np.floor((z+1)*9.5)*7.3)*np.sin(x*57+np.floor((z+1)*9.5)*3.1)>-.35)
        c.append(np.where(col2[:,None],GOLD*1.5,WARM*.20))
    q.append(box(-1.42,1.42,-.10,-.04,-1.02,1.02,5000));c.append(np.tile(np.array([.55,.18,.10])*.6,(5000,1)));return np.concatenate(q).astype(np.float32),np.concatenate(c)
BKQ,BKC=bookpts()
def sB4(B,t):
    g=win(t,3.95,10.35,.5,.5)
    if g<=0:return
    a=.5-.10*(t-4);C=cam((3.7*math.sin(a),2.55,-3.7*math.cos(a)),(0,.62,0),0,1250);sky(B,C,g*.6,t);draw(B,BKQ,BKC*(.62*g),.0085,C,maxr=6)
    n=5200;k=(np.arange(n)*.618+t*.13)%1;an=np.arange(n)*2.399+t*.5+k*3;w=.12+.95*k**1.2;draw(B,np.stack([w*np.cos(an),.12+2.3*k,w*np.sin(an)*.8],1),WARM*(.42*g*np.sin(np.pi*k)**1.3)[:,None],.0085,C,focus=4,coc=.04,maxr=9)
    x,y,_,_=at(C,(0,.25,0));glow(B,x,y,46,WARM,.35*g)
# ---------- C gifts then twelve
def sC4(B,t):
    g=win(t,10.0,15.25,.5,.4)
    if g>0:
        C=cam((.5*math.sin((t-12.5)*.4),.75,-3.5),(0,.42,0),0,1300);sky(B,C,g*.7,t)
        for i,(x,t0) in enumerate(((-.78,12.65),(0,13.35),(.78,14.4))):
            e=eo(t0-.08,t0+.35,t);b=.20+.80*e+.9*math.exp(-max(t-t0,0)*4)*(t>t0);s=2.5*(.85+.15*e);q=rotY(GF[i],t*.7+i)*s;q[:,1]*=1.0;draw(B,q+np.array([x,.45+.03*math.sin(t*2+i),0],np.float32),GCOL[i]*([.17,.085,.20][i]*g*b),.0125,C,maxr=8)
            if e>0:x_,y_,_,_=at(C,(x,.45,0));glow(B,x_,y_,30,GCOL[i],.16*g*e)
            if i==1 and e>0:smoke(B,C,(x,.72,0),t,g*e,1.0,2200)
            th_=RG[:,[0,2,1]]*[.34,1,.34];draw(B,th_+[x,.02,0],GCOL[i]*(.35*g*b),.009,C,maxr=5)
    g=win(t,14.95,19.2,.4,.5)
    if g>0:
        k=ss(16.4,18.0,t);C=cam((1.1*math.sin((t-17)*.25),1.5+1.0*k,lerp(-5.6,-8.4,k)),(0,1.2-.15*k,.6*k),0,1250);sky(B,C,g,t);dunes(B,C,g*.8)
        for i in range(12):
            j=[5,6,4,7,3,8,2,9,1,10,0,11][i];an=(j-5.5)/5.5*1.12;x=3.0*math.sin(an);z=2.4-3.0*math.cos(an)+.7
            if i<3:x0=[0,1.05,-1.05][i];z0=0;a_=1
            else:x0,z0=x,z;a_=ss(16.5+(i-3)*.13,16.8+(i-3)*.13,t)
            kk=ss(16.3,17.2,t) if i<3 else 1
            if a_>0:magus(B,C,(lerp(x0,x,kk),0,lerp(z0,z,kk)),[MC[0],MC[1],MC[2],np.array([.3,.9,.6]),VI*.9,SK*.8][i%6],g*a_,t,0,1,None,0,-.25*x,1 if i<3 else 2)
# ---------- D names
NMS=[('MELCHIOR',19.05),('GASPAR',19.95),('BALTAZAR',20.6)];NP_=[textpts([(n,560+i*190,150)],15000) for i,(n,_) in enumerate(NMS)];NA=Q_.random(15000)*6.283;NR=Q_.random(15000)
def sD4(B,t):
    g=win(t,18.7,26.1,.5,.5)
    if g<=0:return
    C=cam((0,0,-5),(0,0,0),t*.02);sky(B,C,g*.7,t);draw(B,DUST,WARM*(.30*g),.009,C,focus=4,coc=.05,maxr=9);old=ss(21.8,24.2,t)
    for i,(n,t0) in enumerate(NMS):
        k=np.clip((t-t0+.15-NR*.18)/.45,0,1);k=1-(1-k)**3;o=np.clip((t-25.3-NR*.4)/.8,0,1)**2;sp=(1-k)*(180+500*NR)+o*(150+400*NR);x=NP_[i][:,0]+np.cos(NA)*sp+1.*np.sin(t*4+NA*3);y=NP_[i][:,1]+np.sin(NA)*sp+1.*np.cos(t*3+NA*5)
        dots(B,x,y,x,y,1.6,lerp([MC[0]*1.3,MC[1]*1.25,GOLD*1.1][i],WARM*.55,old*.6)*((.15+.25*np.sin(t*5+NA*4)**6+.05*k)*g*(k>0))[:,None])
# ---------- E Persia
def cols():
    q=[]
    for x in(-2.7,-1.65,1.65,2.7):
        for z in(0,2.2,4.4):
            n=2300;h=Q_.random(n)*3.4;a=np.floor(Q_.random(n)*18)/18*6.283;rad=.17-.012*h;q.append(np.stack([x+rad*np.cos(a),h,z+rad*np.sin(a)],1));q.append(box(x-.27,x+.27,-.02,.14,z-.27,z+.27,350));q.append(box(x-.36,x+.36,3.4,3.56,z-.16,z+.16,450));v=sph(260)
            for s in(-1,1):q.append(v*[.13,.15,.12]+[x+s*.32,3.70,z])
    return np.concatenate(q).astype(np.float32)
CLQ=cols();ALT=np.concatenate([box(-.42,.42,0,.12,-.42,.42,1300),box(-.26,.26,.12,.62,-.26,.26,2200),box(-.40,.40,.62,.76,-.40,.40,1600)]).astype(np.float32)
CST=np.array([(250,330),(380,250),(520,360),(660,270),(810,350),(900,240),(560,520),(330,500),(780,520),(450,640)],float);CLN=[(0,1),(1,2),(2,3),(3,4),(4,5),(2,6),(6,7),(6,8),(6,9)]
def sE4(B,t):
    g=win(t,25.7,37.0,.6,.6)
    if g<=0:return
    k=ss(29.8,36,t);C=cam((.9*math.sin((t-31)*.12),1.25+.2*k,-6.4+1.0*k),(0,2.05+.35*k,1),0,1200);sky(B,C,g*1.1,t);dunes(B,C,g*.5);e=ss(28.6,30.0,t);dl=np.linalg.norm(CLQ-[0,1,0],axis=1)
    draw(B,CLQ,(GOLD*.60*np.exp(-dl/2.6)[:,None]+NIGHT*.28)*(g*(.25+.75*e)),.0105,C,maxr=6,fog=(7,6));draw(B,ALT,GOLD*(.30*g),.009,C,maxr=6)
    n=5200;u=(np.arange(n)*.618+t*.75)%1;a=np.arange(n)*2.399;w=.24*(1-u)**.8*(.35+.65*np.sin(np.pi*np.clip(u+.22,0,1)));q=np.stack([w*np.cos(a)+.05*np.sin(u*9-t*7)*u,.76+u*1.05,w*np.sin(a)],1);draw(B,q,lerp(np.array([1.,.75,.30]),np.array([1.,.20,.05]),u[:,None])*(.42*g*(1-u)**.9)[:,None],.013,C,maxr=8);x,y,_,_=at(C,(0,1.0,0));glow(B,x,y,42,GOLD,.45*g)
    for i,x in enumerate((-.98,.98)):magus(B,C,(x,0,-.15),[WH*.55+CY_*.12,WH*.55+GOLD*.12][i],g*ss(31.9,32.7,t),t,0,1,None,0,-.55*x)
    s=ss(34.8,35.3,t)*g   # constellations
    if s>0:
        for i,(a_,b_) in enumerate(CLN):
            kk=ss(35.0+i*.12,35.4+i*.12,t);p=CST[a_]+(CST[b_]-CST[a_])*np.linspace(0,kk,160)[:,None];dots(B,p[:,0],p[:,1],p[:,0],p[:,1],1.5,CY_*(.38*s))
        for i,(x,y) in enumerate(CST):glow(B,x,y,5.5+1.5*math.sin(t*5+i),WH*.9,1.2*s)
    dn=win(t,33.4,35.2,.35,.4)*g # dreams: drifting spiral
    if dn>0:n=4200;u=np.arange(n)/n;a=u*22+t*1.2;w=30+330*u;px=CX+w*np.cos(a);py=430+w*np.sin(a)*.42;dots(B,px,py,px,py,1.7,lerp(VI*1.2,PK,u[:,None])*(.42*dn*(1-u*.5))[:,None])
# ---------- F catacomb fresco
def arch():
    q=[];n=15000;a=Q_.random(n)*np.pi;rad=2.05+Q_.random(n)**2*.9;q.append(np.stack([rad*np.cos(a),1.55+rad*np.sin(a),-.1+Q_.random(n)*.25],1))
    for s in(-1,1):p=Q_.random((5000,3));q.append(np.stack([s*(2.05+p[:,0]**2*.9),p[:,1]*1.55,-.1+p[:,2]*.25],1))
    for k in(2.05,2.22):a=np.linspace(0,np.pi,1100);q.append(np.stack([k*np.cos(a),1.55+k*np.sin(a),0*a-.12],1))
    return np.concatenate(q).astype(np.float32)
ARQ=arch();WLQ=np.stack([(Q_.random(15000)-.5)*4.1,Q_.random(15000)*3.6,.75+0*Q_.random(15000)+.05*Q_.random(15000)],1).astype(np.float32);WLQ=WLQ[(np.hypot(WLQ[:,0],np.maximum(WLQ[:,1]-1.55,0))<2.05)];WLN=(.6+.4*np.sin(WLQ[:,0]*7+3*np.sin(WLQ[:,1]*5)))[:,None]
def sF4(B,t):
    g=win(t,36.7,43.75,.6,.5)
    if g<=0:return
    k=ss(36.8,42.5,t);C=cam((.7*math.sin((t-40)*.2),1.6,-6.3+1.3*k),(0,1.55,0),0,1250);fl=.88+.08*math.sin(t*11)+.05*math.sin(t*23)
    draw(B,ARQ,(np.array([.75,.42,.22])*.30)*(g*fl),.012,C,maxr=6);draw(B,WLQ,np.array([.80,.40,.20])*WLN*(.17*g*fl),.013,C,maxr=6)
    for i,x in enumerate((-1.1,0,1.1)):magus(B,C,(x-.05,0,.2),[np.array([.35,.75,.45]),np.array([.95,.45,.25]),np.array([.85,.72,.40])][i],g*fl*.9,t,0,ss(39.6,40.0,t),i,0,.75)
    for s in(-1,1):
        n=900;u=(np.arange(n)*.618+t*.9)%1;a=np.arange(n)*2.399;w=.07*(1-u);draw(B,np.stack([s*1.78+w*np.cos(a),2.0+u*.45,-.3+w*np.sin(a)],1),lerp(np.array([1.,.8,.35]),np.array([1.,.25,.05]),u[:,None])*(.45*g*(1-u))[:,None],.013,C,maxr=7);x,y,_,_=at(C,(s*1.78,2.12,-.3));glow(B,x,y,24,GOLD,.6*g*fl)
    c=win(t,41.95,43.6,.2,.3)*g
    if c>0:draw(B,CRN*[3.6,3.6,3.6]+[0,3.05-1.755*3.6,-.3],GOLD*(.85*c),.013,C,maxr=7)
# ---------- G Arabia
def sG4(B,t):
    g=win(t,43.3,49.0,.6,.5)
    if g<=0:return
    k=ss(43.3,49,t);C=cam((-1.0+1.2*k,1.35,-7.6+.6*k),(-.6,1.75,1),0,1150);yy=np.arange(H,dtype=np.float32);hz=at(C,(0,1.35,500))[1];u=np.clip((hz-yy)/900,0,1);gr=np.array([1.,.42,.12])*np.exp(-u/.16)[:,None]*.42+np.array([.55,.16,.30])*np.exp(-u/.5)[:,None]*.24;gr[yy>hz]*=.15;B+=(gr[:,None,:]*g).astype(np.float32);sky(B,C,g*.8,t)
    dunes(B,C,g*1.1,off=t*.42,col=np.array([.75,.34,.14]),hl=GOLD);caravan(B,C,t,g*.95,x0=1.6+.35*(t-46))
    for x,c in((.62,1),(-1.62,2)):
        q=rotY(GF[c],t*.5)*2.5+np.array([x,.42,-3.1],np.float32);draw(B,q,GCOL[c]*((.09 if c==1 else .19)*g*ss(46.4,47.0,t)),.0125,C,maxr=8)
        if c==1:smoke(B,C,(x,.75,-3.1),t,g*1.2*ss(46.4,47.0,t),1.7,3200)
# ---------- H cathedral + shrine
def cathedral():
    q=[]
    for s in(-1,1):
        x=s*.62
        for i in range(5):q.append(box(x-.36+.02*i,x+.36-.02*i,i*.62,i*.62+.60,-.36,.36,2300))
        n=8200;h=Q_.random(n)**1.35;a=np.floor(Q_.random(n)*8)/8*6.283+.39+Q_.normal(size=n)*.02;rad=.34*(1-h);q.append(np.stack([x+rad*np.cos(a),3.08+h*1.95,rad*np.sin(a)],1))
        for cx in(-.33,.33):
            for cz in(-.33,.33):h=Q_.random(420);q.append(np.stack([x+cx+Q_.normal(size=420)*.02*(1-h),2.95+h*.75,cz+Q_.normal(size=420)*.02*(1-h)],1))
    q.append(box(-.30,.30,0,1.75,-.34,.3,2600));h=Q_.random(1500);q.append(np.stack([(Q_.random(1500)-.5)*.62*(1-h),1.75+h*.62,-.34+0*h],1))
    a=np.linspace(0,6.283,700);q.append(np.stack([.19*np.cos(a),1.35+.19*np.sin(a),-.37+0*a],1));q+= [np.stack([.19*np.cos(b)*np.linspace(0,1,60),1.35+.19*np.sin(b)*np.linspace(0,1,60),-.37+0*np.linspace(0,1,60)],1) for b in np.linspace(0,6.283,12,endpoint=False)]
    q.append(box(-.55,.55,0,1.6,.4,4.2,9000));return np.concatenate(q).astype(np.float32)
KTQ=cathedral();_w=((np.sin(KTQ[:,0]*42)>.55)&(np.sin(KTQ[:,1]*10.1)>-.2)&(KTQ[:,2]<-.3)&(KTQ[:,1]<3.05))
def shrine():
    Q=[];NN=[];CC=[]
    def put(p,n,u,v,wall):
        # u along the face (arcade), v height above the base
        m=len(p);z=u%1;arch=(np.abs(z-.5)<.33)&(v<.27+.13*np.sqrt(np.clip(1-((z-.5)/.33)**2,0,1)))&(v>.05);fig=arch&(((z-.5)/.15)**2+((v-.17)/.12)**2<1)|(arch&(((z-.5)/.08)**2+((v-.31)/.045)**2<1))
        if wall:b=np.where(fig,1.25,np.where(arch,.07,.55));c=np.tile(GOLD,(m,1));g=(v>.44)&(v<.50);k=np.floor(u*4)%3;c[g&(k==0)]=np.array([.15,.45,1.])*1.7;c[g&(k==1)]=np.array([1.,.10,.18])*1.7;b=np.where(g,.9,b)
        else:b=.28+.55*(np.abs((u*3)%1-.5)<.07)+.55*(np.abs((v*3.4)%1-.5)<.08);c=np.tile(GOLD,(m,1))
        Q.append(p);NN.append(np.tile(n,(m,1)));CC.append(c*b[:,None])
    def gable(x,y,w,h,d,rh,k):
        L_=math.hypot(w,rh)
        for sg in(-1,1):
            m=int(26000*2*d*h*k);z=Q_.random(m)*2-1;v=Q_.random(m)*h;put(np.stack([x+sg*w+0*z,y+v,z*d],1),(sg,0,0),(z+1)*2.5,v,True)
            m=int(26000*2*w*(h+rh*.5)*k);X=Q_.random(m)*2-1;v=Q_.random(m)*(h+rh);ok=v<h+rh*(1-np.abs(X));X=X[ok];v=v[ok];put(np.stack([x+X*w,y+v,0*X+sg*d],1),(0,0,sg),(X+1)*1.5,v,True)
            m=int(26000*2*d*L_*k);z=Q_.random(m)*2-1;u=Q_.random(m);put(np.stack([x+sg*w*(1-u),y+h+u*rh,z*d],1),(sg*rh/L_,w/L_,0),(z+1)*1.5,u,False)
        z=np.linspace(-d,d,500);put(np.stack([x+0*z,y+h+rh+.02*np.abs(np.sin(z*30)),z],1),(0,1,0),0*z+.5,0*z+.5,False)
    gable(-.45,0,.43,.52,1.05,.30,1.);gable(.45,0,.43,.52,1.05,.30,1.);gable(0,.80,.43,.50,1.05,.38,1.);return np.concatenate(Q).astype(np.float32),np.concatenate(NN).astype(np.float32),np.concatenate(CC)
SHQ,SHN,SHC=shrine();SHG=Q_.random(len(SHQ))
def sH4(B,t):
    g=win(t,48.6,53.4,.6,.5)
    if g>0:
        k=ss(48.7,53.2,t);a=-.42+.12*(t-49);C=cam((7.2*math.sin(a),.75+.9*k,-7.2*math.cos(a)+.4*k),(0,2.72,.3),0,1190);sky(B,C,g,t);dl=KTQ[:,1]/5
        draw(B,KTQ,np.where(_w[:,None],GOLD*.85,NIGHT*.40+CY_*.07+WARM*.06)*(.62*g),.0085,C,maxr=6);draw(B,FLO*[2,1,2]+[0,.86,0],NIGHT*(.22*g),.012,C,maxr=5,fog=(6,4))
    g=win(t,52.9,60.0,.5,.6)
    if g>0:
        a=.75-.17*(t-53);C=cam((4.3*math.sin(a),1.75,-4.3*math.cos(a)),(0,.95,0),0,1250);gl=np.sin(SHG*60+t*3)**12
        draw(B,DUST,GOLD*(.35*g),.008,C,focus=4,coc=.05,maxr=8);v=C[1]-SHQ;v/=np.linalg.norm(v,axis=1,keepdims=True);f=np.clip((SHN*v).sum(1)*1.7,0,1);l=(.50+.65*np.clip(SHN@np.array([.45,.55,-.70]),0,1))*f;draw(B,SHQ,(SHC*np.array([1.05,.86,.52])*(l*.075)[:,None]+WARM*(gl*.045*f)[:,None])*g,.0085,C,maxr=6)
        for r_ in(1.5,1.9):draw(B,RG[:,[0,2,1]]*r_+[0,-.02,0],GOLD*(.30*g),.009,C,maxr=5)
        e=win(t,54.5,59.6,.4,.5)*g;x,y,_,_=at(C,(0,.75,0));glow(B,x,y,70,WARM,.05*e)
# ---------- I
def sI4(B,t):
    g=win(t,59.6,68.0,.6,.9)
    if g<=0:return
    k=ss(59.8,67.5,t);C=cam((-10.8+1.6*k,1.45+.9*k,-2.9),(4,2.6+.35*k,1.6),0,1250);e=ss(64.0,65.0,t);sky(B,C,g*(1+.4*e),t);dunes(B,C,g*(.8+.5*e),off=t*.42);caravan(B,C,t,g*(.65+.45*e),x0=-1.6+.45*(t-60));star(B,CX+20,430,30+44*e,g*(.45+.75*e),t);x2,y2,_,_=at(C,(9,.3,1));beam(B,CX+20,430,x2,y2,g*e*.7,60)
# ---------- overlays
def hud4(c,t):
    if t<3.85:
        o=1-ss(3.6,3.85,t);z=1+.02*t;c.save();c.translate(540,1395);c.scale(z,z);txt(c,'E SE OS TRÊS REIS MAGOS',0,-112,70,(1,1,1),o);txt(c,'NÃO FOSSEM TRÊS,',0,-6,94,(1,1,1),o*(.32+.68*ss(1.5,1.7,t)));txt(c,'NEM REIS?',0,126,124,AC,o*(.32+.68*ss(2.95,3.1,t)));c.restore()
    def tag(k,v,a,col=AC,sz=66,x0=170,w0=740):
        if a>0:panel(c,x0,185,w0,205,a);label(c,k,248,a,col,36,4);txt(c,v,540,348,sz,(1,1,1),a)
    label(c,'EVANGELHO DE MATEUS, CAPÍTULO 2',240,win(t,4.5,10.0),AC,36,2)
    for i,(s,t0) in enumerate((('QUANTOS ERAM?',5.4),('QUAIS OS NOMES?',6.9),('ERAM REIS?',8.9))):
        a=win(t,t0,10.1,.25,.35);y=330+i*92
        if a>0:panel(c,150,y-58,780,80,a);txt(c,s,190,y,44,(1,1,1),a,align=0);txt(c,'NÃO DIZ',890,y,44,(1,.42,.42),a*ss(t0+.35,t0+.55,t),align=1)
    for s,x,t0,cc in(('OURO',248,12.65,AC),('INCENSO',540,13.35,(.8,.9,1)),('MIRRA',832,14.4,(1,.6,.45))):txt(c,s,x,1120,54,cc,win(t,t0,15.2,.2,.3))
    a=win(t,17.35,19.1,.2,.4)
    if a>0:txt(c,'12?',540,330,190,AC,a)
    a=win(t,22.6,26.0,.4,.4);y=int(round(500*ss(22.8,24.3,t),-1))
    if a>0:tag('OS NOMES APARECEM POR VOLTA DO','ANO '+str(y),a,AC,92)
    tag('PÉRSIA','ATUAL IRÃ',win(t,30.0,33.0),AC,80)
    tag('ARTE MAIS ANTIGA DOS MAGOS','ROMA, SÉCULO III',win(t,37.6,41.5),AC,66)
    a=win(t,41.95,43.6,.2,.3)
    if a>0:c.set_source_rgba(1,.25,.3,a);c.set_line_width(16);c.set_line_cap(cairo.LINE_CAP_ROUND);k=ss(42.5,42.8,t);c.move_to(400,250);c.line_to(400+280*k,250+230*k);c.stroke();k=ss(42.7,43.0,t);k and (c.move_to(680,250),c.line_to(680-280*k,250+230*k),c.stroke())
    tag('OUTRA HIPÓTESE','ARÁBIA',win(t,45.6,48.7),AC,84)
    tag('CATEDRAL DE COLÔNIA','ALEMANHA',win(t,50.7,53.0),AC,78)
    tag('RELÍQUIAS EM COLÔNIA','DESDE 1164',win(t,53.6,57.6),AC,80)
    a=win(t,58.0,59.7,.2,.3)
    if a>0:txt(c,'SEM PROVAS',540,330,104,(1,.42,.42),a)
r.FL=[(3.15,.05),(24.3,.04)];r.SH=[(3.15,8),(17.45,6),(24.3,8),(42.75,8),(58.1,8)]
import r3 as _r3
_r3.CRW=np.zeros((1,3),np.float32)-[0,900,0]
L=r.L;F=r.F;P=r.P;W=r.W;H=r.H
def frame4(t):
    B=np.zeros((H,W,3),np.float32)
    if t<4.6:sA4(B,t,1-ss(4.0,4.55,t),t)
    for a,b,f in((3.9,10.4,sB4),(9.9,19.3,sC4),(18.6,26.2,sD4),(25.6,37.1,sE4),(36.6,43.8,sF4),(43.2,49.1,sG4),(48.5,60.1,sH4),(59.5,68.1,sI4)):
        if a<t<b:f(B,t)
    if t>67.3:sA4(B,t-END,ss(67.4,68.6,t),t)
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.42+cv2.GaussianBlur(q,(0,0),7)*.30+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.40
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=bgd3(t*63/69)
    fl=sum(a*math.exp(-(t-s)*9) for s,a in r.FL if 0<=t-s<1);k=sum(a*math.exp(-(t-s)*7) for s,a in r.SH if 0<=t-s<1)
    out=np.zeros((H,W,4),np.uint8);L.finish(P(B),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud4(c,t);r.caption(c,t);s.flush();return out
if __name__=='__main__':
    r.frame=frame4
    if sys.argv[1]=='s':
        import time;ims=[];tt=[]
        for x in map(float,sys.argv[3:]):z=time.time();o=frame4(x)[...,:3];tt.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        while len(ims)%7:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]));print(max(tt))
    else:
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../magos/seg/{i:02d}')
