from r3 import *
import r,r3
r.W,r.H=2560,1440;r.CX,r.CY=1280.,872.;W,H=2560,1440
R4=np.random.default_rng(8);f0=1500.
body=[((-.02,.50,0),(-.02,1.02,0),.50,.37),((.06,.45,0),(.10,.62,0),.46,.44),((-.02,1.02,0),(.06,1.36,0),.34,.27)]
head=[((.06,1.56,0),(.10,1.62,0),.335,.32),((.32,1.60,0),(.50,1.66,0),.185,.135)]
ears=[((-.03,1.90,s*.235),(-.04,1.95,s*.245),.105,.10) for s in(-1,1)]
limb=[]
for s in(-1,1):
    limb+=chain([(.02,.27,s*.30),(.55,.24,s*.36),(.86,.20,s*.38)],[.26,.20,.165])+[((.90,.20,s*.38),(.93,.38,s*.39),.16,.13)]
    limb+=chain([(.02,1.12,s*.30),(.22,.80,s*.47),(.52,.62,s*.40)],[.155,.135,.12])
BQ_,BN_=cached('../capa/bear',lambda:surface(body+head+ears+limb,150000,17.))
nose=[((.62,1.71,0),(.63,1.71,0),.062,.06)];NQ,NN=cached('../capa/nose',lambda:surface(nose,3500,20.))
ry=lambda q,a:rotY(q,a)
def main():
    B=np.zeros((H,W,3),np.float32);t=2.0;hz=r.CY
    C=(np.eye(3,dtype=np.float32),np.array([0,.36,0],np.float32),f0)
    yy=np.arange(H,dtype=np.float32);u=np.clip((hz-yy)/900,0,1)
    gr=np.array([1.,.40,.13])*np.exp(-u/.075)[:,None]*.62+np.array([.70,.20,.42])*np.exp(-u/.20)[:,None]*.34+np.array([.10,.17,.55])*np.exp(-u/.7)[:,None]*.32
    gr[yy>hz]*=np.exp(-(yy[yy>hz]-hz)/50)[:,None]*.5
    xs=np.exp(-((np.arange(W)-1500)/1150.)**2);B+=(gr[:,None,:]*xs[None,:,None]).astype(np.float32)
    n=5200;x=R4.random(n)*W;y=R4.random(n)*(hz-30);m=R4.random(n)**6*1.7+.09;m=m*np.clip((hz-y)/260,0,1);c=np.where((R4.random(n)<.25)[:,None],WARM,WH);dots(B,x,y,x,y,1.0+m*.9,c*m[:,None])
    # star trails high up (seen on TVs)
    n=420;rad=120+1500*np.sqrt(R4.random(n));a=R4.random(n)*6.283;v=R4.random(n)**3*.35+.04;k=np.linspace(0,.55,150);px=1790+rad[:,None]*np.cos(a[:,None]+k);py=610+rad[:,None]*np.sin(a[:,None]+k);fd=np.clip((430-py)/200,0,1);ok=(py>-5)&(fd>0)&(px>-5)&(px<W+5);dots(B,px[ok],py[ok],px[ok],py[ok],1.1,(WH*.8+CY_*.2)*(v[:,None]*fd*np.ones_like(k))[ok][:,None])
    # sea + sand
    X,Z=np.meshgrid(np.linspace(-34,34,900),np.geomspace(11,75,260));X=X.ravel().astype(np.float32);Z=Z.ravel().astype(np.float32);h=(.05*np.sin(X*1.1+Z*.5)+.04*np.sin(Z*2.1+X*.4)+.03*np.sin(X*3.3+Z*2.7)).astype(np.float32)-.02
    x,y,_,_=proj(np.stack([X,h,Z],1),C);rf=np.exp(-((x-1790)/(26+(y-hz)*.9))**2);gl=np.clip(np.sin(Z*7+X*5)*.5+.5,0,1)**3
    draw(B,np.stack([X,h,Z],1),NIGHT*.15*(.5+7*np.clip(h,0,1))[:,None]+np.array([1.,.42,.2])*(.10*np.clip(h*9+.4,0,1))[:,None]+WH*(rf*(.25+1.3*gl)*.7)[:,None],.013,C,maxr=4)
    X,Z=np.meshgrid(np.linspace(-9,9,620),np.linspace(1.4,11.4,240));X=X.ravel().astype(np.float32);Z=Z.ravel().astype(np.float32);h=(.035*np.sin(X*1.7+Z*2.2)+.02*np.sin(X*4.1-Z*3)).astype(np.float32)-.03;draw(B,np.stack([X,h,Z],1),(GOLD*.050+NIGHT*.055)*(.45+.55*np.clip(Z/9,0,1))[:,None]*.9,.0085,C,maxr=3.5)
    # atom cloud (left) and Jupiter (right): visible on desktop
    q,cc=OQ[0],OC[0];q=rotX(q,.25);x=250+q[:,0]*98;y=690-q[:,1]*98;dots(B,x,y,x,y,1.35,cc*.13);glow(B,250,690,6,WH,.7)
    q=rotX(rotY(SP,.9),.12);l=np.array([-.75,.35,-.55]);l/=np.linalg.norm(l);v=q[:,2]<0;li=np.clip(q@l,0,1)**.8;PX_,PY_=2270+q[v,0]*128,690-q[v,1]*128
    dk=np.hypot(np.arange(W)[None]-2270,np.arange(H)[:,None]-690);B*=(1-.93*np.clip((129-dk)/2,0,1))[...,None].astype(np.float32)
    dots(B,PX_,PY_,PX_,PY_,1.5,JC[v]*(np.clip(-q[v,2]*3,.1,1)*(.02+li[v]))[:,None]*.60)
    # palm behind the bear
    s=np.linspace(0,1,9000);px=-4.75+.55*s+.35*s**2;py=2.75*s;tr=np.stack([px+R4.normal(size=9000)*.045*(1.2-s*.6),py,9.6+R4.normal(size=9000)*.045],1);draw(B,tr,(GOLD*.45+PK*.10)*.34*(.45+.35*(np.sin(s*170)>.2))[:,None],.0085,C,maxr=4)
    for i in range(11):
        an=-.35+i*(3.84/10);L_=1.25+.15*math.sin(i*2.3);k=R4.random(5200);dx,dy=math.cos(an),math.sin(an);cx=dx*L_*k;cy=dy*L_*k*.75-.85*k**2.1;sd=np.sign(R4.random(5200)-.5);w=R4.random(5200)**.8*.26*np.sin(np.pi*np.clip(k*.93+.05,0,1))**.7;comb=(np.sin(k*95)>-.35);fx=-3.85+cx+w*sd*.35*dy;fy=2.76+cy-w*(.75+.25*sd*dx);Q=np.stack([fx,fy,9.6+sd*w*.5],1)[comb];kk=w[comb]
        draw(B,Q,(np.array([.10,.75,.50])*.55+CY_*.06)*.30*(.85-.9*kk)[:,None],.0085,C,maxr=4)
    # bear
    a=.42;S=1.0;o=np.array([-2.62,-.03,8.6],np.float32)
    tl=.20;ct,st=math.cos(tl),math.sin(tl);RT_=np.array([[ct,st,0],[-st,ct,0],[0,0,1]],np.float32);pv=np.array([.05,1.42,0],np.float32)
    def tilt(q,n):
        w=np.clip((q[:,1]-1.24)/.22,0,1)[:,None];return lerp(q,(q-pv)@RT_+pv,w).astype(np.float32),lerp(n,n@RT_,w).astype(np.float32)
    bq,bn=tilt(BQ_,BN_);nq,nn=tilt(NQ,NN)
    q=rotY(bq,a)*S;n=rotY(bn,a);li=shade(q,n,(C[0],C[1]-o,C[2]),1.15,(.8,.65,-.25));fur=.82+.36*np.sin(BQ_[:,0]*31+3*np.sin(BQ_[:,1]*23))*np.sin(BQ_[:,1]*37+BQ_[:,2]*29);col=np.tile(GOLD*.62+np.array([.16,.04,.0]),(len(q),1));mz=(BQ_[:,0]>.30)&(BQ_[:,1]>1.42);col[mz]=WARM*.72;ei=(BQ_[:,1]>1.86)&(np.abs(BQ_[:,2])>.14)&(bn[:,0]>.3);col[ei]=PK*.35+GOLD*.4
    # floral shirt
    sh_=(BQ_[:,1]>.50)&(BQ_[:,1]<1.33)&(np.hypot(BQ_[:,0]-.52,BQ_[:,1]-.62)>.26);fl=np.sin(BQ_[:,0]*13+1)*np.sin(BQ_[:,1]*14)*np.cos(BQ_[:,2]*12+.6);col[sh_]=np.where(fl[sh_][:,None]>.32,GOLD*.95+PK*.15,np.where(fl[sh_][:,None]<-.36,PK*.85,np.array([.06,.42,.62])))
    M=np.zeros_like(B);draw(M,np.concatenate([q+o,rotY(nq,a)*S+o]),np.ones(3)*.6,.013,C,maxr=5);m=cv2.GaussianBlur(np.clip(M[...,0],0,1),(0,0),1.2);B*=(1-.97*m)[...,None]
    v=C[1]-(q+o);v/=np.linalg.norm(v,axis=1,keepdims=True);fc=(n*v).sum(1);lk=np.array([.75,.45,-.45]);lk/=np.linalg.norm(lk);li=(fc>0)*(.20+.95*np.clip(n@lk,0,1)**1.2)*np.clip(fc*1.6,.0,1)+(fc>0)*(1-np.clip(fc,0,1))**4*.30*np.clip(n[:,0]+.5,0,1)
    col[~(sh_|mz|ei)]=np.array([.80,.38,.13]);draw(B,q+o,col*(li*fur*.36)[:,None],.0060,C,maxr=4)
    # solid dark sunglasses with a star glint
    out=[];fr=[]
    def face(p):q,_=tilt(np.array(p,np.float32),np.array(p,np.float32));return rotY(q,a)*S+o
    n2=rotY(nn,a);draw(B,rotY(nq,a)*S+o,(NIGHT*.012+WH*.007)*(shade(rotY(nq,a),n2,(C[0],C[1]-o,C[2]),1.2,(.8,.65,-.25)))[:,None],.006,C,maxr=4)
    x,y,_,_=[v for v in at(C,(0,0,8.6))];sx,sy=1790,610;star(B,sx,sy,34,1.0,0.,WH*.95)
    return B,C,face
B,C,face=main()
qq=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(qq,(W//16,H//16),interpolation=cv2.INTER_AREA)
bl=cv2.GaussianBlur(qq,(0,0),2)*.36+cv2.GaussianBlur(qq,(0,0),6)*.26+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.34;bl=f32(np.maximum(cv2.resize(bl,(W,H)),0))
nb=cv2.resize(neb.T.copy(),(W,H),interpolation=cv2.INTER_CUBIC);bg=f32(nb[...,None]*np.float32([.05,.055,.19])+np.float32([.007,.010,.032]))
out=np.zeros((H,W,4),np.uint8);r.L.finish(P(B),P(bl),P(bg),P(noise),W,H,F(1.25),F(0),0,0,P(out))
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s)
# sunglasses
th=np.linspace(0,2*np.pi,60)
def lens(z):
    p=[(.365+.02*abs(math.cos(x)),1.735+.085*math.sin(x)*(1 if math.sin(x)>0 else 1.15),z+.125*math.cos(x)) for x in th];xx,yy_,_,_=proj(face(p),C);return xx,yy_
xa,ya,_,_=proj(face([(.36,1.77,-.20),(.02,1.80,-.335)]),C);c.set_line_width(7);c.set_source_rgb(.02,.03,.07);c.move_to(xa[0],ya[0]);c.line_to(xa[1],ya[1]);c.stroke()
for z in(.145,-.145):
    xx,yy_=lens(z);c.move_to(xx[0],yy_[0]);[c.line_to(p,q) for p,q in zip(xx[1:],yy_[1:])];c.close_path();c.set_source_rgb(.015,.02,.06);c.fill_preserve();c.set_line_width(3);c.set_source_rgba(.45,.85,1,.95);c.stroke()
    gx,gy=float(xx.mean()+5),float(yy_.mean()-3);c.set_source_rgba(1,1,1,.95)
    for dx,dy in((0,9),(7,0)):c.move_to(gx-dx,gy-dy);c.line_to(gx+(1 if dx==0 else 0),gy+(1 if dy==0 else 0));c.line_to(gx+dx,gy+dy);c.line_to(gx-(1 if dx==0 else 0),gy-(1 if dy==0 else 0));c.fill()
X0=1085
txt(c,'CIÊNCIA QUE DÁ',X0,725,82,(1,1,1),1,align=0);txt(c,'UM NÓ NA CABEÇA',X0,812,82,CC,1,align=0);txt(c,'FÍSICA · UNIVERSO · CURIOSIDADES',X0+3,861,30,(1.,.86,.62),1,LB,align=0,track=3.4)
s.flush();img=out[...,:3];cv2.imwrite('../capa/Capa UrsoLitorando.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,94])
g=img.copy();cv2.rectangle(g,(662,551),(1898,889),(0,255,255),2);cv2.rectangle(g,(0,508),(2559,931),(0,0,255),2);cv2.imwrite('../capa/guia.png',cv2.resize(g,(1280,720),interpolation=cv2.INTER_AREA));cv2.imwrite('../capa/faixa.png',img[508:931,507:2053])
