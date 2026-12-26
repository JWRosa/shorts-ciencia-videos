import sys
from r4 import *
import r,r4,t5
r.CAP=t5.CAP;END=t5.END;NF=t5.NF
def sN5(B,t):   # caravan following the star
    g=win(t,4.05,8.75,.55,.6)
    if g<=0:return
    k=ss(4,8.8,t);C=cam((-1.6+1.6*k,1.25,-7.4+.5*k),(-.3,2.35,1),0,1150);e=ss(6.7,7.4,t);sky(B,C,g*(1+.4*e),t);dunes(B,C,g*(1+.3*e),off=t*.42);caravan(B,C,t,g*(.85+.25*e),x0=1.7+.35*(t-6));star(B,CX+150,400,24+34*e,g*(.45+.6*e),t)
L=r.L;F=r.F;P=r.P;W=r.W;H=r.H
def frame5(n):
    t=t5.tau(n);B=np.zeros((H,W,3),np.float32)
    if n<4.6:sA4(B,n,1-ss(4.0,4.55,n),n)
    if 4<n<8.8:sN5(B,n)
    if n>=8.2:
        for a,b,f in((3.9,10.4,sB4),(9.9,19.3,sC4),(18.6,26.2,sD4),(25.6,37.1,sE4),(36.6,43.8,sF4),(43.2,49.1,sG4),(48.5,60.1,sH4),(59.5,68.1,sI4)):
            if a<t<b:f(B,t)
    if n>END-1.7:sA4(B,n-END,ss(END-1.6,END-.4,n),n)
    q=cv2.resize(B,(W//4,H//4),interpolation=cv2.INTER_AREA);e=cv2.resize(q,(W//16,H//16),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(q,(0,0),2.2)*.42+cv2.GaussianBlur(q,(0,0),7)*.30+cv2.resize(cv2.GaussianBlur(e,(0,0),5),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*.40
    bl=f32(np.maximum(cv2.resize(bl,(W,H),interpolation=cv2.INTER_LINEAR),0));bg=bgd3(n*63/END)
    fl=sum(a*math.exp(-(n-t5.inv(s))*9) for s,a in r.FL if 0<=n-t5.inv(s)<1);k=sum(a*math.exp(-(n-t5.inv(s))*7) for s,a in r.SH if 0<=n-t5.inv(s)<1)
    out=np.zeros((H,W,4),np.uint8);L.finish(P(B),P(bl),P(bg),P(noise),W,H,F(1.25),F(fl),int(k*math.sin(n*91)),int(k*math.cos(n*77)),P(out))
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H,data=memoryview(out.reshape(-1)),stride=W*4);c=cairo.Context(s)
    if n<4 or n>=8.2:hud4(c,t)
    r.caption(c,n);s.flush();return out
if __name__=='__main__':
    r.frame=frame5
    if sys.argv[1]=='s':
        ims=[cv2.resize(frame5(x)[...,:3],(300,533),interpolation=cv2.INTER_AREA) for x in map(float,sys.argv[3:])]
        while len(ims)%7:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]))
    else:
        for i in map(int,sys.argv[2:]):enc(i*60,min((i+1)*60,NF),f'../../magos/seg5/{i:02d}')
        print('done')
