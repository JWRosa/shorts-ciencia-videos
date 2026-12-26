import sys
from r import *
import r,t2
r.CAP=t2.CAP;END=63.4;NF=int(END*30)
R2=np.random.default_rng(9)
SK=np.array([1.0,.50,.30]);RED=np.array([1.,.22,.18]);TEAL=np.array([.2,1.,.75])
# ---------- SDF bodies -> surface points
def sdf(p,caps,k):
    s=0
    for a,b,ra,rb in caps:
        a=np.array(a,np.float32);b=np.array(b,np.float32);ab=b-a;h=np.clip(((p-a)@ab)/max(ab@ab,1e-6),0,1)
        s=s+np.exp(-k*(np.sqrt(((p-a-h[:,None]*ab)**2).sum(1))-(ra+(rb-ra)*h)))
    return -np.log(s+1e-30)/k
def surface(caps,n,k=14.,pad=.15):
    out=[];nn=[];vol=[]
    A=np.array([np.linalg.norm(np.subtract(c[1],c[0]))*(c[2]+c[3])+(c[2]+c[3])**2 for c in caps]);A/=A.sum()
    tot=0
    while tot<n:
        i=R2.choice(len(caps),n,p=A);h=R2.random(n);a=np.array([c[0] for c in caps])[i];b=np.array([c[1] for c in caps])[i];rr_=np.array([[c[2],c[3]] for c in caps])[i]
        v=R2.normal(size=(n,3));v/=np.linalg.norm(v,axis=1,keepdims=True);p=(a+(b-a)*h[:,None]+v*(rr_[:,0]+(rr_[:,1]-rr_[:,0])*h)[:,None]*1.05).astype(np.float32)
        for it in range(6):
            d=sdf(p,caps,k);e=.004;gr=np.stack([sdf(p+np.eye(3,dtype=np.float32)[j]*e,caps,k)-d for j in range(3)],1)/e;gr/=np.linalg.norm(gr,axis=1,keepdims=True)+1e-6
            p=p-gr*np.clip(d,-.1,.1)[:,None]
        ok=np.abs(sdf(p,caps,k))<.006;out.append(p[ok]);nn.append(gr[ok]);tot+=ok.sum()
    return np.concatenate(out)[:n].astype(np.float32),np.concatenate(nn)[:n].astype(np.float32)
def chain(ps,rs):return[(ps[i],ps[i+1],rs[i],rs[i+1]) for i in range(len(ps)-1)]
hand=chain([(0,0,0),(0,.75,.16),(.02,1.5,.12),(.05,2.6,-.1)],[.235,.285,.31,.38])
for x,y,s,L in((.62,2.7,1.,1.),(1.16,2.62,.95,.95),(1.62,2.45,.82,.8)):
    hand+=chain([(x,y,-.1),(x+.02,y-.55*L,-.72*L),(x,y-.05,-1.22*L),(x-.03,y+.55*L,-.98*L)],[.37*s,.31*s,.28*s,.24*s])
hand+=chain([(.35,4.2,-.25),(-.35,3.45,-.62),(-.18,2.6,-1.05),(.35,2.05,-1.28)],[.46,.36,.30,.25])
for x,y in((.08,2.65),(.6,2.75),(1.12,2.65),(1.55,2.5)):hand+=[((x,y,-.1),(.45+x*.38,4.5,-.05),.38,.42)]
hand+=[((.75,4.5,-.05),(.95,8.5,.1),.52,.72)]
def cached(name,f):
    fn=f'../toque/{name}.npz'
    if not os.path.exists(fn):q,n=f();np.savez(fn,q=q,n=n)
    d=np.load(fn);return d['q'],d['n']
HQ,HN=cached('hand',lambda:surface(hand,62000,13.))
_ti=-.62;HQ=rotX(HQ,_ti);HN=rotX(HN,_ti)
HQ=rotY(HQ,.25);HN=rotY(HN,.25);HQ[:,1]-=HQ[np.linalg.norm(HQ,axis=1)<.6,1].min();tip=HQ[HQ[:,1]<.02].mean(0);HQ-=[tip[0],0,tip[2]]
def fig(caps,n,name):return cached(name,lambda:surface(caps,n,16.))
# seated person, side view facing -x ; seat top at y=0
seat=[((.10,1.62,0),(.06,1.70,0),.21,.22),((.12,1.30,0),(.10,1.42,0),.09,.09),((.16,.95,-.16),(.16,.95,.16),.19,.19),((.15,1.12,-.24),(.15,1.12,.24),.10,.10),((.14,.55,-.10),(.14,.55,.10),.19,.19),((.14,.95,0),(.14,.25,0),.20,.19)]
for z in(-.15,.15):
    seat+=chain([(.12,.17,z),(-.62,.17,z*1.2),(-.60,-.72,z*1.25),(-.82,-.80,z*1.3)],[.165,.125,.085,.065])
    seat+=chain([(.15,1.10,z*1.85),(.10,.66,z*2.2),(-.38,.42,z*1.5)],[.085,.07,.06])
PQ,PNn=fig(seat,42000,'seated')
def box(x0,x1,y0,y1,z0,z1,n):
    p=R2.random((n,3));f=R2.integers(0,6,n);A=np.array([(y1-y0)*(z1-z0)]*2+[(x1-x0)*(z1-z0)]*2+[(x1-x0)*(y1-y0)]*2);f=R2.choice(6,n,p=A/A.sum())
    for i in range(6):p[f==i,i//2]=i%2
    return p*[x1-x0,y1-y0,z1-z0]+[x0,y0,z0]
CHQ=np.concatenate([box(-.55,.42,-.07,0,-.42,.42,9000),box(.36,.43,0,1.15,-.42,.42,8000)]+[box(x,x+.07,-.85,-.07,z,z+.07,1300) for x in(-.55,.35) for z in(-.42,.35)]).astype(np.float32)
# hugging pair
def stand(sx):
    # person on side sx (+1 right, facing left)
    X=.17*sx;c=[((X*1.0+.04*sx,1.66,.10*sx),(X*.9+.02*sx,1.74,.10*sx),.17,.18),((X*1.2,1.38,.03*sx),(X*1.05,1.50,.07*sx),.08,.08),((X*1.25,1.24,-.20),(X*1.25,1.24,.20),.10,.10),((X*1.3,1.05,-.09),(X*1.3,1.05,.09),.15,.15),((X*1.45,.72,-.08),(X*1.45,.72,.08),.145,.145),((X*1.3,1.1,0),(X*1.45,.65,0),.16,.15)]
    for z in(-.11,.11):c+=chain([(X*1.5,.66,z),(X*1.6,.06,z*1.1),(X*1.75,-.55,z*1.1),(X*1.0,-.62,z*1.1)],[.13,.095,.065,.05])
    for z,y in((-.24,1.24),(.24,1.24)):
        up=.10 if sx*z>0 else -.08
        c+=chain([(X*1.25,y,z),(-.10*sx,y+up-.05,z*1.38),(-.50*sx,y+up*1.2-.06,z*.55),(-.52*sx,y+up*1.4-.04,-z*.15)],[.085,.065,.055,.05])
    return c
HA,HAn=fig(stand(1),36000,'hugA');HB,HBn=fig(stand(-1),36000,'hugB')
def shade(q,n,C,rim=1.,li=(-.5,.7,-.5)):
    v=C[1]-q;v=v/np.linalg.norm(v,axis=1,keepdims=True);f=(n*v).sum(1);l=np.array(li);l=l/np.linalg.norm(l)
    return np.where(f>-.05,(.10+.55*np.clip(n@l,0,1)**1.4+rim*(1-np.clip(f,0,1))**2.6),.03)
rnd=R2.random(70000).astype(np.float32)
def hand_draw(B,C,off,g,col=SK,scat=0.,t=0.,C0=None,off0=None,fade_y=None):
    q=HQ+np.array(off,np.float32);c=shade(HQ,HN,(C[0],C[1]-np.array(off,np.float32),C[2]))[:,None]*(lerp(col,CY_,np.clip(1-HQ[:,1]/1.6,0,1)[:,None]*.65))
    if scat:q=q+HN*(rnd[:len(q),None]**3*scat*(1+.5*np.sin(t*3+rnd[:len(q),None]*20)))
    if fade_y:c=c*np.clip(1-(HQ[:,1]-fade_y)/2.2,0,1)[:,None]
    q0=None if off0 is None else q-np.array(off,np.float32)+np.array(off0,np.float32)
    draw(B,q,c*(.62*g),.0085,C,C0,q0,maxr=9)
# phone slab
px_,pz_=np.meshgrid(np.linspace(-1.55,1.55,125),np.linspace(-3.1,3.1,250));PX=px_.ravel().astype(np.float32);PZ=pz_.ravel().astype(np.float32)
def rr2(x,z,w,h,r):return np.hypot(np.maximum(np.abs(x)-w+r,0),np.maximum(np.abs(z)-h+r,0))-r
_in=rr2(PX,PZ,1.55,3.1,.35)<0;PX=PX[_in];PZ=PZ[_in];_e=rr2(PX,PZ,1.55,3.1,.35)
th=np.linspace(0,1,2600);edge=[]
_c=[(1.2,2.75,0),(-1.2,2.75,1),(-1.2,-2.75,2),(1.2,-2.75,3)]
for i,(x,z,k) in enumerate(_c):
    a=np.linspace(k*np.pi/2,(k+1)*np.pi/2,160);edge.append(np.stack([x+.4*np.cos(a),z+.4*np.sin(a)],1));x2,z2,_=_c[(i+1)%4];e=edge[-1][-1];b=(k+1)*np.pi/2;f=np.array([x2+.4*np.cos(b),z2+.4*np.sin(b)]);edge.append(e+(f-e)*np.linspace(0,1,700 if k%2==0 and False else 500)[:,None])
EDG=np.concatenate(edge)
def phone(B,C,t,g,force=0.,rip=()):
    rd=np.hypot(PX,PZ);y=np.zeros_like(rd);e=.16+.10*np.sin(PX*2.2+t*.8)*np.cos(PZ*1.5-t*.6)
    for s in rip:
        if t>s:
            u=t-s;w=np.exp(-((rd-u*2.4)/.16)**2)*math.exp(-u*1.2);y+=.10*w;e+=1.6*w
    e=e+force*np.exp(-rd**2/.10)*1.6
    col=lerp(np.array([.12,.25,1.]),CY_,np.clip(e,0,1)[:,None])*(e*.75*g)[:,None]
    draw(B,np.stack([PX,y,PZ],1),col,.0085,C,maxr=8)
    for yy,m in((0,.8),(-.16,.35)):draw(B,np.stack([EDG[:,0],0*EDG[:,0]+yy,EDG[:,1]],1),(WH*.6+CY_*.4)*(m*g*.6),.010,C,maxr=8)
def gapglow(B,C,h,g,t):
    n=1500;a=R2.random(n)*6.283;rr_=R2.random(n)**.6*.55;q=np.stack([rr_*np.cos(a),h*(R2.random(n)),rr_*np.sin(a)],1);draw(B,q,CY_*(.55*g)*np.exp(-(rr_/.32)**2)[:,None],.010,C,maxr=9)
    x,y,z,k=proj(np.array([[0,h*.5,0]],np.float32),C);glow(B,x[0],y[0],16,CY_*.7+.3,.9*g)
# ---------- A
def camA(u):
    a=-.98+.085*u;return cam((6.5*math.sin(a),1.9-.03*u,-6.5*math.cos(a)),(.1,1.05,0),.03*math.sin(u*.7),1400)
hA=lambda u:.09+.75*(1-ss(-1.6,1.25,u))+.02*math.sin(u*2)
def push(t):return 1-ss(4.35,5.15,t)
def sA(B,u,g,t):
    C=camA(u);z=ss(4.3,5.2,u)
    if z>0:
        p=lerp(C[1],np.array([.05,.25,-.55]),z**2);tg=lerp(np.array([.1,1.05,0]),np.array([0,.22,0]),ss(4.2,4.8,u));C=cam(p,tg,.03,1400)
    h=hA(u);f=ss(.5,1.2,u)
    phone(B,C,u,g,f,(1.2,3.6));hand_draw(B,C,(0,h,0),g,scat=.05,t=u);gapglow(B,C,h,g*f*(1+.2*math.sin(u*9)),u)
    draw(B,DUST,WH*(.22*g),.008,C,focus=6,coc=.04,maxr=8)
# ---------- B dive
ux,uz=np.meshgrid(np.linspace(-3.2,3.2,330),np.linspace(-3.2,4.6,330));UX=ux.ravel().astype(np.float32);UZ=uz.ravel().astype(np.float32)
_wa=np.sin(UX*1.3+1)*.25+np.sin(UZ*1.1)*.22;_rr=np.hypot(UX*1.15+.1,UZ*.85-.2)+_wa*.35+.10*np.arctan2(UZ-.2,UX+.1);UH=.5+.5*np.cos(_rr*17);UH=UH**.6
UP=np.zeros(len(UX));_sw=np.where(UH>.93)[0];_sw=R2.choice(_sw,260)
def skin(B,t):
    g=win(t,4.75,7.95,.5,.5)
    if g<=0:return
    u=ss(4.7,7.9,t);h=lerp(3.6,.16,u**1.1);C=cam((.5*(1-u),h,-3.0*(1-u)-.06),(.0,0,.9*(1-u)+.12*0),.25*(1-u),1300);h0=lerp(3.6,.16,ss(4.7,7.9,t-1/60)**1.1);C0=cam((.5*(1-u),h0,-3.0*(1-u)-.06),(.0,0,.9*(1-u)),.25*(1-u),1300)
    y=-.10*(1-UH)-.05*(UX**2+UZ**2)*.35;li=.10+.95*UH**2.5;col=lerp(np.array([.55,.12,.16]),SK*1.1,UH[:,None])*(li*.55*g)[:,None]
    draw(B,np.stack([UX,y,UZ],1),col,.0105,C,C0,near=.03,focus=max(h*1.1,.1),coc=.012,maxr=22,fog=(4,3))
_cc=[]
while len(_cc)<150:
    p=(R2.random(3)*2-1)*[3.2,4.6,3.4]+[0,0,2.6]
    if all(np.linalg.norm(p-q)>.98 for q in _cc) or len(_cc)==0:_cc.append(p if _cc else np.array([0,0,2.7]))
_cc=np.array(_cc);CS=sph(330);CP=np.concatenate([c+CS*(.50+.03*np.sin(CS[:,:1]*5+i)) for i,c in enumerate(_cc)]).astype(np.float32);CNn=np.tile(CS,(len(_cc),1)).astype(np.float32)
CNU=np.concatenate([c+R2.normal(size=(60,3))*.075 for c in _cc]).astype(np.float32);CORG=np.concatenate([c+sph(26)*R2.uniform(.2,.42,(26,1)) for c in _cc]).astype(np.float32);CT=np.repeat(R2.random(len(_cc)),330)
def cells(B,t):
    g=win(t,7.3,10.35,.5,.45)
    if g<=0:return
    mk=lambda t:cam((.9*(1-ss(7.2,9.6,t)),.5*(1-ss(7.2,9.6,t)),-2.6+3.0*ss(7.2,9.5,t)+2.28*ss(9.2,10.35,t)**2),(0,0,2.7),.5-.16*(t-7),1300);C=mk(t);C0=mk(t-1/60);d=np.linalg.norm(C[1]-[0,0,2.7])
    v=C[1]-CP;v/=np.linalg.norm(v,axis=1,keepdims=True);f=np.abs((CNn*v).sum(1));col=lerp(np.array([1.,.42,.38]),np.array([.85,.40,1.]),CT[:,None])*(.09+.95*(1-f)**2.2)[:,None]*g
    draw(B,CP,col,.011,C,C0,near=.12,focus=max(d,.4),coc=.03,maxr=14,fog=(2.5,3));draw(B,CORG,AM*(.35*g),.016,C,C0,near=.12,fog=(2.5,3),maxr=14);draw(B,CNU,(VI*.7+WH*.3)*(.24*g),.02,C,C0,near=.12,maxr=20,fog=(2.5,3))
_s=np.linspace(-9,9,8200);HEL=[np.stack([np.cos(_s*1.55+o),_s*.75,np.sin(_s*1.55+o)],1) for o in(0,2.3)]
HEL=[(h+R2.normal(size=h.shape)*.075).astype(np.float32) for h in HEL]
_b=np.arange(-9,9,.36);BP=[];BCc=[]
for i,s in enumerate(_b):
    a=np.array([math.cos(s*1.55),s*.75,math.sin(s*1.55)]);b=np.array([math.cos(s*1.55+2.3),s*.75,math.sin(s*1.55+2.3)]);k=R2.random((190,1));BP.append(a+(b-a)*k+R2.normal(size=(190,3))*.04);cc=[(AM,TEAL),(PK,CY_)][i%2] if i%3 else (CY_,PK);BCc.append(np.where(k<.5,cc[0],cc[1]))
BP=np.concatenate(BP).astype(np.float32);BCc=np.concatenate(BCc)
def dna(B,t):
    g=win(t,9.85,12.6,.5,.45)
    if g<=0:return
    mk=lambda t:cam((0,1.4-.5*(t-9.8),lerp(-9,-3.9,ss(9.6,11.2,t))+2.75*ss(11.5,12.6,t)**2),(0,.9-.45*(t-9.8),0),.45,1350);C=mk(t);C0=mk(t-1/60);ro=lambda t:.9*t
    d=-C[1][2]
    for h in HEL:draw(B,rotY(h,ro(t)),(CY_*.55+WH*.35)*(.30*g),.016,C,C0,rotY(h,ro(t-1/60)),focus=max(d-.6,.5),coc=.04,maxr=16)
    draw(B,rotY(BP,ro(t)),BCc*(.42*g),.014,C,C0,rotY(BP,ro(t-1/60)),focus=max(d-.6,.5),coc=.04,maxr=16)
# ---------- C atom + repulsion
AQ=(sph(40000)*np.where(R2.random(40000)<.25,np.abs(R2.normal(size=40000))*.14+.05,np.clip(R2.normal(size=40000)*.17+.62,0.05,1.5))[:,None]).astype(np.float32)
def atom(B,t):
    g=win(t,12.0,17.2,.5,.7)
    if g<=0:return
    e=ss(16.4,17.2,t);d=lerp(7,2.75,eo(12.0,13.3,t))-.25*ss(13.3,16.4,t)
    f=lambda t:rotY(rotX(AQ*(1+.05*np.sin(t*4+ph[:40000]*2))[:,None],.3),t*.7);b=1+.9*math.exp(-abs(t-15.35)*3);C=cam((0,.3,-d),(0,0,0),.1*math.sin(t))
    q=f(t);draw(B,q*(1+e*.8),CY_*(.085*g*b*(.6+.4*np.sin(t*8+ph[:40000]*3)))[:,None]+VI*(.02*g),.0065,C,None,f(t-1/60)*(1+e*.8),focus=max(d-.6,.5),coc=.04,maxr=10)
    x,y,z,k=proj(np.zeros((1,3),np.float32),C);glow(B,x[0],y[0],9,AM*.6+.4,1.3*g)
    draw(B,DUST,WH*(.25*g),.008,C,focus=3,coc=.04,maxr=8)
def epos(t,s):  # head-on repulsion, turning at 17.75
    u=t-17.75;return np.array([s*(math.sqrt((u*1.9)**2+.30**2)),s*(.10+.12*u),0.],np.float32)
def repel(B,t):
    g=win(t,16.5,19.5,.5,.5)
    if g<=0:return
    C=cam((.5*math.sin((t-18)*.5),.35,-4.3),(0,0,0),.06*math.sin(t));q=DV.copy();e=np.zeros(len(q),np.float32)
    for s in(-1,1):
        for lag in(0,.08,.18,.3):
            p=epos(t-lag,s);d=q-p;r2=(d*d).sum(1);w=np.exp(-r2/.11)*(1-lag*2.2);q=q+d*(w*.7)[:,None];e+=w
    u=t-17.75
    if u>0:
        rad=np.sqrt((q**2).sum(1));w=np.exp(-((rad-u*2.6)/.16)**2)*math.exp(-u*1.6);e+=1.1*w;q=q+q/(rad[:,None]+.01)*(w*.12)[:,None]
    draw(B,q,(np.array([.16,.22,.42])*(.35+.4*DS[:,None])+CY_*e[:,None]*.8)*(.75*g),.0075,C,focus=4.3,coc=.05,maxr=9)
    for s in(-1,1):
        ts=np.linspace(0,.5,60);tr=np.array([epos(t-a,s) for a in ts]);draw(B,tr,CY_*(np.exp(-ts*7)*.7*g)[:,None],.035,C,maxr=18);x,y,z,k=proj(epos(t,s)[None],C);glow(B,x[0],y[0],17,CY_*.6+.4,1.9*g)
    if u>-.6: # field lines squeezed between them
        n=700;a=R2.random(n)*2-1;yy=R2.normal(size=n)*.5;x_=a*.10*(1+yy**2*3);draw(B,np.stack([x_,yy,R2.normal(size=n)*.05],1),(PK*.6+WH*.3)*(.45*g*math.exp(-abs(u)*4))*np.exp(-yy**2*3)[:,None],.010,C,maxr=8)
# ---------- D two surfaces
ACL=(sph(300)*np.clip(R2.normal(size=(300,1))*.035+.43,.03,.6)).astype(np.float32)
lat=[]
for j in range(0,3):
    for i in range(-4,5):
        for l in range(2):lat.append((i+(l%2)*.5+(j%2)*.0,-l*.86,j*.95))
LTb=np.array(lat,np.float32);LTt=LTb*[1,-1,1]+np.c_[R2.normal(size=(len(lat),1))*.10,R2.normal(size=(len(lat),1))*.09+0,R2.normal(size=(len(lat),1))*.1];LTt=LTt.astype(np.float32)
nA=len(lat);rA=R2.random((nA,1,3))*6
def gapD(t):
    return .95+3.4*(1-ss(19.0,24.6,t))-.36*ss(24.6,26.1,t)+.35*ss(26.45,27.2,t)+(.018*math.sin(t*46)*ss(24.6,26,t)*(1-ss(26.4,26.7,t)))
def forceD(t):return min(1.,(.6/max(gapD(t),.55))**2.6)
def sD(B,t):
    g=win(t,18.9,27.5,.6,.5)
    if g<=0:return
    G=gapD(t);fo=forceD(t);C=cam((1.5*math.sin((t-22)*.13),.25+.15*math.sin(t*.4),-4.9+.5*ss(19,25,t)),(0,0,1.2),.05*math.sin(t*.5),1250)
    for L,sg,col in((LTt,1,SK*.9),(LTb,-1,CY_*.9)):
        base=ACL[None]+.03*np.sin(rA+t*3);c=L[:,None,:]+[0,sg*(G/2+.0),0]
        q=np.broadcast_to(base,(nA,300,3)).copy();fr=(np.abs(L[:,1])<.4)[:,None]
        sq=.42*fo;yy=q[...,1];q[...,1]=np.where(fr,np.where(yy*sg<0,yy*(1-sq*1.1),yy*(1+.25*sq))+sg*.13*fo,yy);q[...,0]=np.where(fr,q[...,0]*(1+.16*fo),q[...,0]);q=(q+c).reshape(-1,3).astype(np.float32)
        br=np.where(fr,1+1.3*fo*np.clip(-ACL[None,:,1]*sg*2.4,0,1),.75).reshape(-1)
        v=np.array([0,0,-1.]);dk=np.tile(.30+1.0*(1-np.abs(ACL[:,2])/.45).clip(0,1)**1.5,nA);draw(B,q,(col+WH*.12)*(.46*g*br*dk)[:,None],.0115,C,near=.3,maxr=8,fog=(4.7,.75))
        nu=c[:,0]+np.stack([0*L[:,0],(np.abs(L[:,1])<.4)*sg*.10*fo,0*L[:,0]],1);draw(B,nu,(AM*.4+WH*.6)*(.9*g),.045,C,near=.3,maxr=12,fog=(4.7,.75))
    n=int(5200*min(1,fo*1.4+.04));ph_=R2.random(n);s=np.sign(R2.random(n)-.5);x=R2.uniform(-4.5,4.5,n);z=R2.uniform(-1,4,n);k=(np.arange(n)*.618+t*2.2)%1;y=s*k*G*.42
    draw(B,np.stack([x,y,z],1),(CY_*.35+WH*.55+PK*.2)*(.55*g*(.25+fo)*np.sin(np.pi*k))[:,None],.011,C,None,np.stack([x,y-s*.05*(1+fo),z],1),near=.3,maxr=7,fog=(4.6,2.6))
# ---------- E Pauli
LV=[-1.15,-.35,.40,1.10];LR=[.80,1.05,1.30,1.55]
def slot(l,s,t):a=t*.55*(1 if l%2==0 else -1)+l*.9+s*np.pi;return np.array([LR[l]*math.cos(a),LV[l],LR[l]*math.sin(a)],np.float32)
ORD=[(0,0),(0,1),(1,0),(1,1),(2,0)]
def spin(B,C,p,s,g,col):
    x,y,z,k=proj(p[None],C);glow(B,x[0],y[0],15,col*.7+.3,1.7*g)
    yy=np.linspace(-.17,.17,50);sg=1 if s==0 else -1;ar=np.concatenate([np.stack([0*yy,yy,0*yy],1)]+[np.stack([d*np.linspace(0,.07,16),sg*(.17-np.linspace(0,.08,16)),0*np.linspace(0,1,16)],1) for d in(-1,1)]);draw(B,ar+p,WH*(.5*g),.009,C,maxr=6)
def pauli(B,t):
    g=win(t,27.0,34.0,.6,.45)
    if g<=0:return
    C=cam((.9*math.sin((t-30)*.25),1.35,-5.4+.5*ss(27,33,t)),(0,.02,0),.0,1350)
    x,y,z,k=proj(np.array([[0,-.35,0]],np.float32),C);glow(B,x[0],y[0],14,AM,.0)
    draw(B,DUST,WH*(.22*g),.008,C,focus=5,coc=.04,maxr=8);hit=ss(32.9,33.0,t)*math.exp(-max(t-32.95,0)*2.6)
    for l in range(4):
        a=ss(27.2+l*.22,27.8+l*.22,t);m=TH<=2*np.pi*a+.01;c=CY_*.8 if l else lerp(CY_,RED,min(1,hit*1.5));draw(B,np.stack([LR[l]*np.cos(TH[m]),0*TH[m]+LV[l],LR[l]*np.sin(TH[m])],1),c*((.38+1.2*hit*(l==0))*g),.010,C,maxr=7)
    for i,(l,s) in enumerate(ORD):
        t0=28.0+i*.42;k=eo(t0,t0+.55,t)
        if t<t0:continue
        p=slot(l,s,t)+[0,3.2*(1-k),0];spin(B,C,p.astype(np.float32),s,g*min(1,k*3),CY_)
    if t>30.9:
        tg=slot(0,0,t);st=np.array([-2.4,2.2,-1.2]);k=ss(31.0,32.93,t)**1.6;p=lerp(st,tg+[-.13,.05,-.05],k)
        if t>32.93:
            v=ss(32.93,33.7,t);en=slot(2,1,t);p=lerp(tg+[-.13,.05,-.05],en,v)+np.array([-1.1,.5,-.6])*math.sin(math.pi*v)
        p=p.astype(np.float32);x,y,z,k=proj(p[None],C);cc=lerp(PK,RED,.4) if t<33.5 else CY_;spin(B,C,p,0 if t<33.3 else 1,g,cc)
        if hit>.02:glow(B,x[0],y[0],40*hit+4,RED,2.2*hit*g)
def slam(B,t):
    g=win(t,33.6,37.55,.45,.6)
    if g<=0:return
    a=.75-.12*(t-34);C=cam((6.2*math.sin(a),1.7,-6.2*math.cos(a)),(.1,1.1,0),.0,1400)
    H_=lambda t:.10+2.4*(1-ss(33.6,35.95,t)**2.2)+.20*math.sin(math.pi*ss(35.97,36.6,t))
    h=H_(t);phone(B,C,t,g,ss(35.7,35.98,t)*(1.0+.8*math.exp(-max(t-35.98,0)*3)),(35.97,36.2));hand_draw(B,C,(0,h,0),g,scat=.05,t=t,off0=(0,H_(t-1/60),0));gapglow(B,C,h,g*ss(35.6,35.97,t),t);u=t-35.97
    if 0<u<1.4:
        n=2600;r0=np.random.default_rng(3);v=r0.normal(size=(n,3));v[:,1]=np.abs(v[:,1])*.45;v/=np.linalg.norm(v,axis=1,keepdims=True)*r0.uniform(.8,3,(n,1));f=lambda u:(v*(1-math.exp(-max(u,0)*3))*2.2).astype(np.float32)+[0,.06,0]
        draw(B,f(u),(CY_*.7+WH*.3)*(1.1*g*math.exp(-u*2.6)),.010,C,None,f(u-1/60),maxr=8)
# ---------- F chair
def chair(B,t):
    g=win(t,37.1,44.75,.6,.5)
    if g<=0:return
    li=.105*ss(40.3,41.2,t)*(1+.10*math.sin(t*3))+.012;z=ss(41.5,43.3,t);a=-.62+.10*(t-37)
    p=np.array([4.6*math.sin(a),.95,-4.6*math.cos(a)]);p=lerp(p,np.array([-.35,.16,-1.55]),z);tg=lerp(np.array([-.12,.42,0]),np.array([-.12,.02,0]),z);C=cam(p,tg,0,1400)
    q=PQ+np.array([0,li,0],np.float32);draw(B,q,(SK*.8+PK*.12)*(shade(PQ,PNn,C)*.40*g)[:,None],.0075,C,near=.2,maxr=7)
    draw(B,CHQ,np.array([.25,.45,1.])*(.15*g*np.where((CHQ[:,1]>-.01)&(CHQ[:,1]<.01),.45,1.))[:,None],.0065,C,near=.2,maxr=6)
    e=ss(39.6,40.6,t);n=5200;x=R2.uniform(-.52,.30,n);zz=R2.uniform(-.30,.30,n);y=R2.random(n)*(li+.004);draw(B,np.stack([x,y,zz],1),(CY_*.8+WH*.2)*(.10*g*e*(1-.35*z)),.0065,C,near=.2,maxr=7)
    fx=R2.uniform(-1.5,1.5,1400);fz=R2.uniform(-1.2,1.2,1400);draw(B,FLO,np.array([.2,.3,.7])*(.22*g),.008,C,maxr=6,fog=(4,2))
FLO=np.stack([v.ravel() for v in np.meshgrid(np.linspace(-3.5,3.5,70),[-.86],np.linspace(-3,4,70))],1).astype(np.float32)
# ---------- G nerve to brain
def brainpts(n):
    n2=n//7;v=sph(n-n2);x,y,z=v.T;w=x*7+2.2*np.sin(y*5+z*3)+1.6*np.sin(z*6-x*4);u=y*7+2.0*np.sin(x*6+1)+1.5*np.sin(z*5+y*5)
    f=np.sin(w)*np.cos(u)+.55*np.sin(w*1.1+u*1.3+2);m=np.exp(-(f/.17)**2);m=np.maximum(m,np.exp(-((y+.12-.38*x)/.05)**2)*(x<.55));q=v*(1-.09*m)[:,None]*[1.34,1.02,1.05];lo=q[:,1]<-.42;q[lo,1]=-.42+(q[lo,1]+.42)*.55;q[:,1]+=.10*np.clip(x,0,1)*0
    c=sph(n2);mc=np.exp(-(np.sin(c[:,1]*24)/.35)**2);qc=c*(1-.05*mc)[:,None]*[.50,.36,.55]+[.72,-.72,0]
    return np.concatenate([q,qc]).astype(np.float32),np.concatenate([v,c]).astype(np.float32),np.concatenate([m,mc])
BQ,BN,BM=brainpts(42000);BC0=np.array([1.2,12.2,1.2],np.float32)
_m=HQ[HQ[:,1]>3.0]
def npath(s):
    # fingertip -> hand -> forearm -> brain stem (smooth)
    P_=np.array([[0,.05,0],[.1,.9,.45],[.35,2.0,1.35],[.75,3.4,2.4],[1.15,5.2,3.3],[1.4,7.2,3.3],[1.35,9.2,2.3],[1.2,11.4,1.35]]);u=np.clip(np.asarray(s),0,1)*(len(P_)-1);i=np.clip(u.astype(int),0,len(P_)-2);f=(u-i)[:,None];g=lambda k:P_[np.clip(k,0,len(P_)-1)];a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
    return (.5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)).astype(np.float32)
_ns=np.sort(R2.random(9000));NPQ=npath(_ns)+R2.normal(size=(9000,3)).astype(np.float32)*.035
def nerve(B,t):
    g=win(t,44.3,49.55,.5,.5)
    if g<=0:return
    k=ss(46.2,47.35,t);yy=lerp(1.35,12.0,k);tg=np.array([lerp(.15,1.2,k),yy,lerp(0,1.2,k)]);a=-.5+.22*(t-44.3);d=lerp(6.4,5.4,k);mk=lambda yy:cam(np.array([tg[0]+d*math.sin(a),yy+lerp(.7,.35,k),tg[2]-d*math.cos(a)]),(tg[0],yy,tg[2]),0,1400);C=mk(yy);C0=mk(lerp(1.35,12.0,ss(46.2,47.35,t-1/60)))
    if k<.9:phone(B,C,t,g*(1-k),.9,(44.7,45.9));hand_draw(B,C,(0,.09,0),g*(1-.0*k),col=SK*.5,scat=.04,t=t,C0=C0);gapglow(B,C,.09,g*(1-k),t)
    hd=ss(45.9,47.3,t)*1.03;c=np.zeros(9000)
    for i in range(5):h=((t-47.3)*1.5-i*.28);h=hd if i==0 else (h%1.4 if t>47.2 else -1);c+=np.exp(-((_ns-h)/.022)**2)
    draw(B,NPQ,(CY_*.18*ss(45.5,46.1,t)+(AM*.9+WH*.4)*c[:,None]*1.0)*g,.016,C,C0,maxr=9)
    if 0<hd<1.0:x,y,z,k_=proj(npath([hd]),C);glow(B,x[0],y[0],17,AM*.6+.4,1.8*g)
    if k>.2:
        on=ss(47.15,47.5,t);C2=C;v=C[1]-(BQ*1.18+BC0);v/=np.linalg.norm(v,axis=1,keepdims=True);f=(BN*v).sum(1);w=np.zeros(len(BQ));dd=np.linalg.norm(BQ-[0,-.55,0],axis=1)
        for s in(47.2,47.8,48.35):
            if t>s:w+=np.exp(-((dd-(t-s)*2.6)/.17)**2)*math.exp(-(t-s)*.9)
        c=(lerp(np.array([.40,.32,1.]),PK,.35)*(np.where(f>0,.34+.42*(1-np.clip(f,0,1))**2,.0)*(1-.93*BM))[:,None]*(.6+.4*on)+(AM*.9+WH*.3)*(w*1.0*np.where(f>0,1,.15))[:,None])*g
        draw(B,BQ*1.18+BC0,c*.7,.0125,C,C0,maxr=8)
# ---------- H hug
def hug(B,t):
    g=win(t,49.15,54.5,.6,.6)
    if g<=0:return
    a=-.75+.24*(t-49.2);d=3.75-.75*ss(49.4,53.4,t);C=cam((d*math.sin(a),1.25,-d*math.cos(a)),(0,lerp(.75,1.08,ss(49.4,53,t)),0),0,1450);o=.035+.012*math.sin(t*2.4)
    for q,n,s,col in((HA,HAn,1,CY_*.85),(HB,HBn,-1,SK)):
        p=q+np.array([s*o,0,0],np.float32);scz=rnd[:len(q),None]**4*.10*(1+.6*math.sin(t*2));draw(B,p+n*scz,(col*(shade(q,n,C,1.1)*.40*g)[:,None]),.0072,C,maxr=7)
    e=ss(51.2,51.9,t);n=3600;y=R2.uniform(.45,1.75,n);z=R2.normal(size=n)*.13;k=R2.random(n);s=np.sign(R2.random(n)-.5);x=s*k*.05
    draw(B,np.stack([x,y,z],1),(WH*.7+AM*.3)*(.13*g*(.25+e)*(1-k))[:,None],.007,C,maxr=7)
    u=np.linspace(0,1,5000);y=.2+1.9*((u*7+t*.25)%1);an=u*180+t*(1.4);r_=.62+.16*np.sin(u*40);draw(B,np.stack([r_*np.cos(an),y,r_*np.sin(an)],1),(lerp(SK,CY_,(np.cos(an)*.5+.5)[:,None]))*(.18*g*e*np.sin(np.pi*(y-.2)/1.9))[:,None],.008,C,focus=4,coc=.03,maxr=8)
    draw(B,FLO*[1,0,1]+[0,-.68,0],np.array([.2,.3,.7])*(.2*g),.008,C,maxr=6,fog=(4,2))
# ---------- I touch target
FPa=[]
for i in range(15):
    rr_=26+i*17.;n=int(rr_*2.6);a=np.linspace(0,2*np.pi,n,endpoint=False)+i;x=rr_*np.cos(a)*(.80);y=rr_*np.sin(a)*1.08+10*np.sin(a*2+i*.4)+(i*1.2);cut=np.sin(a*3+i*2.1)>-.86;FPa.append(np.stack([x[cut],y[cut],0*x[cut]+i],1))
FPa=np.concatenate(FPa)
XR=R2.uniform(120,900,len(FPa))
def target(B,t):
    g=win(t,54.1,60.1,.5,.6)
    if g<=0:return
    pr=ss(56.4,57.9,t);rel=t-58.15;br=.45+.25*math.sin(t*5)+.9*pr;j=0
    lit=np.clip(pr*17-FPa[:,2],0,1);c=lerp(CY_*.45,WH*.7+CY_*.5,lit[:,None])*((.55+.25*np.sin(t*5-FPa[:,2]*.5)+.5*lit)*g)[:,None];x=CX+FPa[:,0];y=CY+FPa[:,1]
    if rel>0:
        k=1-math.exp(-rel*2.2);d=np.hypot(FPa[:,0],FPa[:,1])+1;x=x+FPa[:,0]/d*k*XR;y=y+FPa[:,1]/d*k*XR;c=c*math.exp(-rel*1.6)
    dots(B,x,y,x,y,3.1,c)
    for i in range(3):
        k=((t*.55+i/3)%1);R=330+230*k;a=TH;q=(CX+R*np.cos(a),CY+R*np.sin(a));dots(B,*q,*q,2.0,CY_*(.45*(1-k)*g*(1-ss(58,58.3,t))))
    if rel>0:
        for d_ in(0,.18,.4):
            u=rel-d_
            if u>0:R=60+u*1150;q=(CX+R*np.cos(TH*1),CY+R*np.sin(TH));dots(B,*q,*q,4,(CY_*.7+WH*.3)*(1.5*math.exp(-u*2.6)*g))
    C=cam((0,0,-5),(0,0,0),t*.03);draw(B,DUST,CY_*(.35*g),.010,C,focus=4,coc=.05,maxr=9)
# ---------- overlays
def panel(c,x0,y0,w0,h0,a):
    if a<=0:return
    c.new_path();r=36
    for ax,ay,s0 in((x0+w0-r,y0+r,-.5),(x0+w0-r,y0+h0-r,0),(x0+r,y0+h0-r,.5),(x0+r,y0+r,1)):c.arc(ax,ay,r,s0*math.pi,(s0+.5)*math.pi)
    c.close_path();c.set_source_rgba(0,.01,.05,.6*a);c.fill()
def zlabel(c,k,v,a,col=CC):
    if a>0:panel(c,220,190,640,190,a);label(c,k,250,a,col,44,10);txt(c,v,540,345,72,(1,1,1),a)
def hud2(c,t):
    if t<1.95:
        o=1-ss(1.65,1.9,t);z=1+.05*t;c.save();c.translate(540,1400);c.scale(z,z);txt(c,'VOCÊ NUNCA',0,-30,140,(1,1,1),o,sh=.7);txt(c,'TOCOU EM NADA',0,92,108,CC,o*(.4+.6*ss(.55,.7,t)),sh=.7);c.restore()
    zlabel(c,'PELE','1 mm',win(t,5.5,7.5),AC);zlabel(c,'CÉLULAS','0,03 mm',win(t,7.75,9.75),(1,.55,.55));zlabel(c,'MOLÉCULA DE DNA','0,000002 mm',win(t,10.1,12.0),CC);zlabel(c,'ÁTOMO','0,0000002 mm',win(t,12.5,14.7),AC)
    label(c,'NUVEM DE ELÉTRONS',250,win(t,15.0,16.7),CC,44,8)
    a=win(t,19.6,27.1,.4,.4)
    if a>0:
        G=gapD(t);nm=.30+.9*(G-.59)/3.4*1.;fo=forceD(t);panel(c,170,170,740,255,a);label(c,'DISTÂNCIA ENTRE OS ÁTOMOS',222,a*.85,size=34,tr=3);txt(c,f'{max(nm,.3):.2f}'.replace('.',',')+' nm',540,302,76,(1,1,1),a)
        x0,w=250,580;c.new_path();c.rectangle(x0,338,w,20);c.set_source_rgba(.6,.75,1,.18*a);c.fill();col=lerp(np.array(CC),np.array([1,.3,.35]),fo**1.5);c.rectangle(x0,338,w*max(fo,.01),20);c.set_source_rgba(*col,a);c.fill();label(c,'EMPURRÃO',400,a*.9,tuple(col),32,5)
        b=win(t,20.0,25.0,.4,.6);label(c,'SEU DEDO',520,b,(1,.72,.5),38,6);label(c,'A TELA',1240,b,CC,38,6)
    label(c,'PRINCÍPIO DA EXCLUSÃO DE PAULI',250,win(t,29.4,33.8),CC,38,2);label(c,'UM ELÉTRON POR ESTADO',312,win(t,30.6,32.8),size=36,tr=3)
    a=win(t,32.95,33.75,.08,.3);txt(c,'OCUPADO!',540,1275,84,(1,.35,.35),a)
    a=win(t,41.9,44.4,.35,.35);panel(c,170,180,740,265,a);label(c,'ENTRE VOCÊ E A CADEIRA',240,a,size=38,tr=3);txt(c,'menos de',540,318,46,(1,1,1),a,LB);txt(c,'0,000000001 m',540,402,78,CC,a)
    label(c,'O NERVO AVISA O CÉREBRO',250,win(t,46.9,49.2),AC,40,3)
    a=win(t,54.9,57.95,.35,.2);z=1+.03*math.sin(t*6);c.save();c.translate(540,330);c.scale(z,z);txt(c,'ENCOSTA AQUI',0,0,108,(1,1,1),a);c.restore();label(c,'↓',415,a*0)
r.FL=[(12.45,.04),(17.75,.06),(32.95,.05),(35.97,.10),(47.2,.04),(58.15,.08),(1.25,.05)]
r.SH=[(1.25,5),(17.75,10),(32.95,16),(35.97,24),(26.1,8),(58.15,12)]
L=r.L;F=r.F;P=r.P;W=r.W;H=r.H
def frame2(t):
    B=np.zeros((H,W,3),np.float32)
    if t<5.3:sA(B,t,1-ss(4.8,5.25,t),t)
    for a,b,f in((4.7,8,skin),(7.2,10.4,cells),(9.8,12.7,dna),(12,17.3,atom),(16.4,19.6,repel),(18.8,27.6,sD),(26.9,34.1,pauli),(33.5,37.6,slam),(37,44.8,chair),(44.2,49.6,nerve),(49.1,54.6,hug),(54,60.2,target)):
        if a<t<b:f(B,t)
    if t>59.3:sA(B,t-END,ss(59.4,60.3,t),t)
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.45+cv2.GaussianBlur(q,(0,0),7)*.35+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.45
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=bgd(58+.0*t) if 0 else bgd2(t)
    fl=sum(a*math.exp(-(t-s)*9) for s,a in r.FL if 0<=t-s<1);k=sum(a*math.exp(-(t-s)*7) for s,a in r.SH if 0<=t-s<1)+3*win(t,25,26.5,.6,.3)
    out=np.zeros((H,W,4),np.uint8);L.finish(P(B),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(t*91)),int(k*math.cos(t*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s);hud2(c,t);r.caption(c,t);s.flush();return out
def bgd2(t):
    x=20+18*math.sin(t*2*math.pi/END);y=60+20*math.cos(t*2*math.pi/END);M=np.float32([[W/180,0,-x*W/180],[0,H/180*.62,-y*H/180*.62*.35]]);n=cv2.warpAffine(neb,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    w=win(t,5,10,.8,.8)+.8*win(t,49.3,54.3,.7,.7);c=lerp(np.array([.035,.045,.15]),np.array([.14,.04,.07]),w);return f32(n[...,None]*c.astype(np.float32)+np.float32([.006,.008,.022]))
if __name__=='__main__':
    r.frame=frame2
    if sys.argv[1]=='s':
        import time;ims=[];tt=[]
        for x in map(float,sys.argv[3:]):z=time.time();o=frame2(x)[...,:3];tt.append(round(time.time()-z,2));ims.append(cv2.resize(o,(300,533),interpolation=cv2.INTER_AREA))
        while len(ims)%6:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]));print(tt)
    else:
        os.chdir('.')
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../toque/seg/{i:02d}')
