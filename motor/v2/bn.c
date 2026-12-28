/* Buraco negro de Schwarzschild (rs=1): raios de luz integrados de verdade.
   Uso: trace() em r6.py. fall=0 camera parada; fall=1 camera em queda livre (vale dentro do horizonte). */
#include <math.h>
#include <stdlib.h>
#define NP 5200
#define NF 520
#define DF 0.0215f
static float *U=0,PI_[NP],BB[NP],EE[NP];
static void table(float r,int fall){
  if(!U)U=malloc(sizeof(float)*NP*NF);
  float be=sqrtf(1/r);
  for(int i=0;i<NP;i++){
    float ps=(i+.5f)*(float)M_PI/NP,s=sinf(ps),c=cosf(ps);if(s<1e-4f)s=1e-4f;
    float E,b,u=1/r,v;
    if(fall){E=1-be*c;b=r*s/(fabsf(E)>1e-4f?E:1e-4f);v=u*(c-be)/s;}
    else{float a=sqrtf(1-u);E=1;b=r*s/a;v=u*c*a/s;}
    BB[i]=b;EE[i]=E;float pi=-1;int out=u<1,dead=(E<=0);float*q=U+(size_t)i*NF;
    for(int k=0;k<NF;k++){
      q[k]=dead?4.f:u;
      if(dead||pi>=0){if(pi>=0){u+=v*DF;v+=-u*DF;if(u<-1)u=-1;}continue;}
      float h=DF,u0=u;
      float a1=-u+1.5f*u*u,u2=u+.5f*h*v,v2=v+.5f*h*a1,a2=-u2+1.5f*u2*u2,u3=u+.5f*h*v2,v3=v+.5f*h*a2,a3=-u3+1.5f*u3*u3,u4=u+h*v3,v4=v+h*a3,a4=-u4+1.5f*u4*u4;
      u+=h*(v+2*v2+2*v3+v4)/6;v+=h*(a1+2*a2+2*a3+a4)/6;
      if(u<1)out=1;
      if((out&&u>=1)||u>60||!(u==u))dead=1;
      else if(u<=0)pi=(k+u0/(u0-u))*DF;
    }
    PI_[i]=pi;
  }
}
static inline float fr(float x){return x-floorf(x);}
static float tex(const float*n,int nw,int nh,float x,float y){ /* x periodico */
  x=fr(x)*nw;y=y<0?0:y>nh-1.01f?nh-1.01f:y;int a=(int)x,b=(int)y;float fx=x-a,fy=y-b;a%=nw;int a2=(a+1)%nw;
  return (n[b*nw+a]*(1-fx)+n[b*nw+a2]*fx)*(1-fy)+(n[(b+1)*nw+a]*(1-fx)+n[(b+1)*nw+a2]*fx)*fy;}
void trace(float*o,int W,int H,float f,float cx,float cy,const float*cp,const float*R,int fall,
  const float*sky,int sw,int sh,float sg,float dg,float rin,float rout,const float*nz,int nw,int nh,float t,const float*pal,float gain){
  float r=sqrtf(cp[0]*cp[0]+cp[1]*cp[1]+cp[2]*cp[2]),c[3]={cp[0]/r,cp[1]/r,cp[2]/r};table(r,fall);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float a=x-cx,b=cy-y,d[3];for(int k=0;k<3;k++)d[k]=a*R[k]+b*R[3+k]+f*R[6+k];
    float il=1/sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);for(int k=0;k<3;k++)d[k]*=il;
    float dc=d[0]*c[0]+d[1]*c[1]+d[2]*c[2],e[3];for(int k=0;k<3;k++)e[k]=d[k]-dc*c[k];
    float s=sqrtf(e[0]*e[0]+e[1]*e[1]+e[2]*e[2]);if(s<1e-5f)s=1e-5f;for(int k=0;k<3;k++)e[k]/=s;
    float ps=atan2f(s,-dc),q=ps*NP/(float)M_PI-.5f;q=q<0?0:q>NP-1.01f?NP-1.01f:q;int i=(int)q;float w=q-i;
    int nr=w>.5f?i+1:i;float pi=PI_[nr];if(PI_[i]>=0&&PI_[i+1]>=0)pi=PI_[i]*(1-w)+PI_[i+1]*w;
    float bb=BB[nr],E=EE[nr],go=fall?1/(E>.12f?E:.12f):1;
    float C[3]={0,0,0},T=1;
    if(dg>0){
      float p0=atan2f(-c[1],e[1]);if(p0<=0)p0+=M_PI;
      for(int k=0;k<3;k++){
        float p=p0+k*(float)M_PI;if(pi>=0&&p>pi)break;float z=p/DF;int j=(int)z;if(j>=NF-1)break;float fz=z-j;
        float*q0=U+(size_t)i*NF+j,*q1=q0+NF;float u=(q0[0]*(1-fz)+q0[1]*fz)*(1-w)+(q1[0]*(1-fz)+q1[1]*fz)*w;
        if(u<=1/rout||u>=1/rin)continue;float R_=1/u,cp_=cosf(p),sp=sinf(p),X=c[0]*cp_+e[0]*sp,Z=c[2]*cp_+e[2]*sp;
        float ph=atan2f(Z,X)/(2*(float)M_PI),om=sqrtf(.5f*u*u*u);
        float per=9.f,a1=fr(t/per),a2=fr(t/per+.5f),w1=1-fabsf(2*a1-1),yy=(R_-rin)/(rout-rin);
        float ro=om*per*2.2f/(2*(float)M_PI);
        float n=w1*tex(nz,nw,nh,ph-ro*(a1-.5f),yy*(nh-1))+(1-w1)*tex(nz,nw,nh,ph-ro*(a2-.5f)+.37f,yy*(nh-1));
        float ny=c[2]*e[0]-c[0]*e[2];float g=sqrtf(1-1.5f*u)/(1+om*bb*ny);g*=go;if(g>2.2f)g=2.2f;
        float ed=(R_-rin)/(.10f*rin);if(ed>1)ed=1;float fo=1-yy;fo=fo*sqrtf(fo);float I=ed*fo*(.18f+1.5f*n*n)*powf(g,2.4f)*powf(rin*u,.7f);
        float tm=g*powf(rin*u,.75f)*(.75f+.5f*n);tm=(tm-.25f)/.85f;tm=tm<0?0:tm>1?1:tm;
        float al=ed*fo*(.35f+1.3f*n);if(al>.94f)al=.94f;
        for(int m=0;m<3;m++){float co=tm<.5f?pal[m]+(pal[3+m]-pal[m])*tm*2:pal[3+m]+(pal[6+m]-pal[3+m])*(tm*2-1);C[m]+=T*co*I*dg;}
        T*=1-al;
      }
    }
    if(pi>=0&&T>.01f&&sg>0){
      float cp_=cosf(pi),sp=sinf(pi),v[3];for(int k=0;k<3;k++)v[k]=c[k]*cp_+e[k]*sp;
      float X=fr(atan2f(v[2],v[0])/(2*(float)M_PI)+1)*sw,Y=acosf(v[1]<-1?-1:v[1]>1?1:v[1])/(float)M_PI*(sh-1);
      int x0=(int)X,y0=(int)Y;float fx=X-x0,fy=Y-y0;x0%=sw;int x1=(x0+1)%sw,y1=y0+1<sh?y0+1:y0;float gg=go*go;if(gg>9)gg=9;if(gg<.15f)gg=.15f;
      for(int m=0;m<3;m++)C[m]+=T*sg*gg*((sky[3*((size_t)y0*sw+x0)+m]*(1-fx)+sky[3*((size_t)y0*sw+x1)+m]*fx)*(1-fy)+(sky[3*((size_t)y1*sw+x0)+m]*(1-fx)+sky[3*((size_t)y1*sw+x1)+m]*fx)*fy);
    }
    float*z=o+3*((size_t)y*W+x);for(int m=0;m<3;m++)z[m]+=C[m]*gain;
  }
}
