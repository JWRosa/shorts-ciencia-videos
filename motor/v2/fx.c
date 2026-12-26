#include <math.h>
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
static inline void blob(float*b,int W,int H,float x,float y,float r,float cr,float cg,float cb){
  float R=r*2.2f; if(R<1.3f){float k=(R*R)/(1.69f);cr*=k;cg*=k;cb*=k;R=1.3f;}
  int x0=(int)ceilf(x-R),x1=(int)floorf(x+R),y0=(int)ceilf(y-R),y1=(int)floorf(y+R);
  if(x1<0||y1<0||x0>=W||y0>=H)return;
  if(x0<0)x0=0; if(y0<0)y0=0; if(x1>=W)x1=W-1; if(y1>=H)y1=H-1;
  float i2=1.f/(R*R);
  for(int j=y0;j<=y1;j++){float dy=j-y,d0=1.f-dy*dy*i2;float*p=b+3*((size_t)j*W+x0);
    for(int i=x0;i<=x1;i++,p+=3){float dx=i-x,k=d0-dx*dx*i2;if(k>0){k*=k;p[0]+=cr*k;p[1]+=cg*k;p[2]+=cb*k;}}}
}
void splat(float*b,int W,int H,int n,const float*x0,const float*y0,const float*x1,const float*y1,const float*r,const float*c){
  for(int i=0;i<n;i++){
    float cr=c[3*i],cg=c[3*i+1],cb=c[3*i+2]; if(cr+cg+cb<0.002f)continue;
    float dx=x1[i]-x0[i],dy=y1[i]-y0[i],L=sqrtf(dx*dx+dy*dy); if(!(L<4000))continue;
    float st=r[i]*0.8f; if(st<1)st=1; int s=(int)(L/st)+1; if(s>90)s=90;
    if(s==1){blob(b,W,H,x0[i],y0[i],r[i],cr,cg,cb);continue;}
    float g=powf(s,-0.72f);cr*=g;cg*=g;cb*=g;
    for(int k=0;k<s;k++){float f=(k+.5f)/s;blob(b,W,H,x0[i]+dx*f,y0[i]+dy*f,r[i],cr,cg,cb);}
  }
}
void finish(const float*b,const float*bl,const float*bg,const uint8_t*noise,int W,int H,float ex,float fl,int sx,int sy,uint8_t*o){
  static float lut[4097];static int ok=0; if(!ok){for(int i=0;i<=4096;i++)lut[i]=255*(1-expf(-i/512.f));ok=1;}
  for(int y=0;y<H;y++){float vy=(y-H*.45f)/(H*.62f);int yy=y+sy;yy=yy<0?0:yy>=H?H-1:yy;
   for(int x=0;x<W;x++){float vx=(x-W*.5f)/(W*.75f);float v=1-0.38f*(vx*vx+vy*vy);if(v<.15f)v=.15f;
    int xx=x+sx;xx=xx<0?0:xx>=W?W-1:xx;size_t k=3*((size_t)yy*W+xx),q=(size_t)y*W+x;
    float n=noise[((y&255)<<8)|(x&255)]/255.f;
    float a[3];for(int c=0;c<3;c++)a[c]=(b[k+c]+bl[k+c]+bg[k+c])*ex*v;
    float mx=a[0]>a[1]?a[0]:a[1];mx=mx>a[2]?mx:a[2]; float w=mx>1.4f?(mx-1.4f)*.22f:0; if(w>1.5f)w=1.5f;
    for(int c=0;c<3;c++){float z=(a[c]+w+fl)*512;int i=z<0?0:z>4095?4095:(int)z;float t=z-i;if(i>=4095)t=0;
      float u=lut[i]+(lut[i+1]-lut[i])*t+n*1.6f-.3f;o[4*q+2-c]=u<0?0:u>255?255:(uint8_t)u;}
    o[4*q+3]=255;}}
}
void rgb24(const uint8_t*a,int n,uint8_t*o){for(int i=0;i<n;i++){o[3*i]=a[4*i+2];o[3*i+1]=a[4*i+1];o[3*i+2]=a[4*i];}}
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
/* subpixel screen: each cell shows img as R,G,B bars */
void screen(float*b,const float*img,int W,int H,float Z,float cx,float cy,float fx,float fy,float cell,float mix,float g){
  float e=1.2f/(cell*Z);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float ix=(x-fx)/Z+cx,iy=(y-fy)/Z+cy;float cu=ix/cell,cv=iy/cell;float iu=floorf(cu),iv=floorf(cv);
    int px=(int)((iu+.5f)*cell),py=(int)((iv+.5f)*cell);px=px<0?0:px>=W?W-1:px;py=py<0?0:py>=H?H-1:py;
    const float*s=img+3*((size_t)py*W+px);float fu=(cu-iu)*3,fv=cv-iv;int c=(int)fu;if(c>2)c=2;fu-=c;
    float m=ss(.18f-3*e,.18f+3*e,fu)*ss(.18f-3*e,.18f+3*e,1-fu)*ss(.09f-e,.09f+e,fv)*ss(.09f-e,.09f+e,1-fv);
    float in=1-.35f*(fv-.5f)*(fv-.5f)*4;float val=(s[c]>1.6f?1.6f:s[c])*.95f+.12f;
    float o[3]={.05f*val,.05f*val,.05f*val};o[c]=val;
    int qx=(int)ix,qy=(int)iy;qx=qx<0?0:qx>=W?W-1:qx;qy=qy<0?0:qy>=H?H-1:qy;const float*q=img+3*((size_t)qy*W+qx);
    float*p=b+3*((size_t)y*W+x);for(int k=0;k<3;k++)p[k]+=g*(mix*q[k]+(1-mix)*o[k]*m*in);}
}
