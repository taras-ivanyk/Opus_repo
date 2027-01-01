/* Draws many thin steel tubes (the wires of a rope) with a depth buffer and lights them like steel in space.   gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp -o rope.so rope.c -lm
   seg: n x 12 floats  x0 y0 z0 r0  x1 y1 z1 r1  ao0 ao1  id  axial(0..)     x right, y down, z away from the camera, all in pixels of the (supersampled) picture
   out: W x H x 4 floats, blue green red cover.   light: sun direction (x,y,z; z towards the camera), sun strength, strength of the light of the Earth from below, rim, exposure */
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float nx,ny,nz,tx,ty,ao,id,v;}G;
static inline float fr(float x){return x-floorf(x);}
static inline float h1(float n){return fr(sinf(n*127.1f+3.3f)*43758.5453f);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
void render(const float*S,int n,int W,int H,const float*L,float*out){
  float*Z=malloc(sizeof(float)*W*H);G*g=malloc(sizeof(G)*W*H);for(int i=0;i<W*H;i++)Z[i]=1e30f;
  const int B=64;int nb=(H+B-1)/B;
  #pragma omp parallel for schedule(dynamic,1)
  for(int b=0;b<nb;b++){int ya=b*B,yb=ya+B>H?H:ya+B;
    for(int i=0;i<n;i++){const float*s=S+12*i;float x0=s[0],y0=s[1],z0=s[2],r0=s[3],x1=s[4],y1=s[5],z1=s[6],r1=s[7],rm=r0>r1?r0:r1;
      float mny=(y0<y1?y0:y1)-rm,mxy=(y0>y1?y0:y1)+rm;if(mxy<ya||mny>=yb)continue;float mnx=(x0<x1?x0:x1)-rm,mxx=(x0>x1?x0:x1)+rm;if(mxx<0||mnx>=W)continue;
      int ia=mny<ya?ya:(int)mny,ib=mxy+1>yb?yb:(int)(mxy+1),ja=mnx<0?0:(int)mnx,jb=mxx+1>W?W:(int)(mxx+1);
      float dx=x1-x0,dy=y1-y0,dz=z1-z0,l2=dx*dx+dy*dy+1e-6f,l=sqrtf(l2),l3=sqrtf(l2+dz*dz),tx=dx/l,ty=dy/l,c=l/l3,sn=dz/l3,te=1.2f/l;      /* c: how far the tube lies in the plane of the picture */
      for(int y=ia;y<ib;y++)for(int x=ja;x<jb;x++){float px=x+.5f-x0,py=y+.5f-y0,t=(px*dx+py*dy)/l2;if(t<-te||t>1+te)continue;float qx=px-dx*t,qy=py-dy*t;t=cl(t,0,1);float r=r0+(r1-r0)*t,d2=qx*qx+qy*qy;if(d2>=r*r)continue;
        float w=sqrtf(r*r-d2),z=z0+dz*t-w;int k=y*W+x;if(z>=Z[k])continue;Z[k]=z;float nx=qx/r,ny=qy/r,nz=w/r;
        float a=nz*sn;nx+=a*tx*1.f;ny+=a*ty*1.f;nz*=c;float q=1/sqrtf(nx*nx+ny*ny+nz*nz);G*p=g+k;p->nx=nx*q;p->ny=ny*q;p->nz=nz*q;p->tx=tx;p->ty=ty;p->ao=s[8]+(s[9]-s[8])*t;p->id=s[10];p->v=s[11]+l3*t;}
    }}
  float lx=L[0],ly=L[1],lz=L[2],sun=L[3],ear=L[4],rim=L[5],ex=L[6];
  #pragma omp parallel for schedule(static)
  for(int k=0;k<W*H;k++){float*o=out+4*k;if(Z[k]>1e29f){o[0]=o[1]=o[2]=o[3]=0;continue;}
    G*p=g+k;float nx=p->nx,ny=p->ny,nz=p->nz,rx=2*nz*nx,ry=2*nz*ny,rz=2*nz*nz-1;
    float side=-nx*p->ty+ny*p->tx;                                                        /* position across the wire, for fine drawn scratches along it */
    float sc=h1(floorf(side*26)+p->id*7.7f)*.6f+h1(floorf(side*61+.5f)+p->id*3.1f)*.4f;float wob=h1(floorf(p->v/90)+p->id*5.3f);float tone=(.80f+.30f*h1(p->id*1.37f))*(.84f+.30f*sc)*(.95f+.1f*wob);
    float nl=nx*lx+ny*ly+nz*lz;nl=nl>0?nl:0;float lt=lx*p->tx+ly*p->ty,ax=lx-lt*p->tx,ay=ly-lt*p->ty,az=lz,al=1/sqrtf(ax*ax+ay*ay+az*az+1e-6f);      /* steel wire shines in a line along itself */
    float rl=(rx*ax+ry*ay+rz*az)*al,ht=lt*lt/(2+2*lz),an=expf(-5*ht);float s1=expf(55*(rl-1))*an,s2=expf(9*(rl-1))*an;
    float e=cl((ry+.30f)/.9f,0,1);e=e*e*(3-2*e);float dk=cl((rx+.15f)/.5f,0,1)*cl((.95f-rx)/.35f,0,1);float en=(.75f+.25f*sinf(rx*9+p->id)*sinf(ry*7+1))*(1-.62f*dk);                     /* the bright Earth below, mirrored in the steel */
    float rm=cl((fabsf(nx)-.55f)/.45f,0,1);rm=rm*rm*(nx>0?1:.35f);float f=.72f+.28f*powf(1-nz,3);
    float a=p->ao,sb=sun*(.16f*nl+1.25f*s1+.42f*s2),eb=ear*e*en;
    float b_=(sb*.97f+eb*1.10f+rim*rm*1.05f+.030f)*tone*f*a,g_=(sb*.985f+eb*.86f+rim*rm*.98f+.027f)*tone*f*a,r_=(sb*1.0f+eb*.66f+rim*rm*.92f+.025f)*tone*f*a;
    b_*=ex;g_*=ex;r_*=ex;o[0]=1-expf(-1.25f*b_);o[1]=1-expf(-1.25f*g_);o[2]=1-expf(-1.25f*r_);o[3]=1;}
  free(Z);free(g);
}
