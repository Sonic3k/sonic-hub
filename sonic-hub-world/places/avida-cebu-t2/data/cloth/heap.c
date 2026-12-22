#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct { float R[9], p[3], f; int w, h; const float *im; } Cam;
static inline int proj(const Cam *c, const float P[3], float *u, float *v){ float d[3]={P[0]-c->p[0],P[1]-c->p[1],P[2]-c->p[2]}; float x=c->R[0]*d[0]+c->R[3]*d[1]+c->R[6]*d[2], y=c->R[1]*d[0]+c->R[4]*d[1]+c->R[7]*d[2], z=c->R[2]*d[0]+c->R[5]*d[1]+c->R[8]*d[2]; if(z>-0.05f) return 0; *u=c->w*0.5f-c->f*x/z-0.5f; *v=c->h*0.5f+c->f*y/z-0.5f; return *u>2&&*v>2&&*u<c->w-3&&*v<c->h-3; }
static inline float smp(const Cam *c,float u,float v){ int i=(int)u,j=(int)v; float a=u-i,b=v-j; const float*q=c->im+j*c->w+i; return (q[0]*(1-a)+q[1]*a)*(1-b)+(q[c->w]*(1-a)+q[c->w+1]*a)*b; }
#define K 9
// rays of the first camera (dir, n x m), heights e0 + k de over Y0; patches of the given frames; cost against the other cameras; own: a patch keeps to what looks like its middle (bilateral)
void volume3(const Cam *C,int nc,int nx,int ny,int ne,const float *dir,float e0,float de,float Y0,float half,const float *fr,int nf,const float *wc,float sig,const unsigned char *use,const float *mid,float *cost){
#pragma omp parallel for schedule(dynamic,2)
  for(int j=0;j<ny;j++) for(int i=0;i<nx;i++){ int o=j*nx+i; if(!use[o]){ for(int k=0;k<ne;k++) cost[(size_t)o*ne+k]=0.6f; continue; } const float*D=dir+3*o;
   for(int k=0;k<ne;k++){ float y=Y0+mid[o]+e0+k*de, t=(y-C[0].p[1])/D[1], O[3]={C[0].p[0]+D[0]*t,y,C[0].p[2]+D[2]*t}; float bc=2;
    for(int n=0;n<nf;n++){ const float*A=fr+6*n,*B=A+3; float val[4][K*K],W[K*K],ws=0; int ok[4]; float u,v; if(!proj(C,O,&u,&v)) break; float g0=smp(C,u,v);
      for(int c=0;c<nc;c++){ ok[c]=1; for(int b=0;b<K&&ok[c];b++) for(int a=0;a<K;a++){ float ta=(a-4)*half*0.25f, tb=(b-4)*half*0.25f, P[3]={O[0]+A[0]*ta+B[0]*tb,O[1]+A[1]*ta+B[1]*tb,O[2]+A[2]*ta+B[2]*tb}; if(!proj(C+c,P,&u,&v)){ ok[c]=0; break; } float g=smp(C+c,u,v); val[c][b*K+a]=g; if(c==0){ float r=((a-4)*(a-4)+(b-4)*(b-4))/16.f, q=(g-g0)/sig; W[b*K+a]=expf(-1.0f*r-0.5f*q*q); ws+=W[b*K+a]; } } if(c==0&&!ok[0]) break; }
      if(!ok[0]) continue; float m0=0,s0=0; for(int a=0;a<K*K;a++){ W[a]/=ws; m0+=W[a]*val[0][a]; s0+=W[a]*val[0][a]*val[0][a]; } s0=sqrtf(fmaxf(s0-m0*m0,0)); float num=0,den=0;
      for(int c=1;c<nc;c++){ if(!ok[c]) continue; float m=0,s=0,r=0; for(int a=0;a<K*K;a++){ m+=W[a]*val[c][a]; s+=W[a]*val[c][a]*val[c][a]; r+=W[a]*val[c][a]*val[0][a]; } s=sqrtf(fmaxf(s-m*m,0)); r=(r-m*m0)/((s+0.004f)*(s0+0.004f)); num+=wc[c]*r; den+=wc[c]; }
      if(den<=0) continue; float co=1-num/den; if(co<bc) bc=co; }
    cost[(size_t)o*ne+k]=bc>1.5f?1.f:bc; } }
}
// semi-global, the price of a jump lower where the picture has an edge (g: how much of the full price)
void sgm3(const float *cost,int nx,int ny,int ne,float p1,float p2,const float *g,float *sum){
  int dirs[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,-1},{1,-1},{-1,1}}; memset(sum,0,sizeof(float)*(size_t)nx*ny*ne);
#pragma omp parallel for
  for(int d=0;d<8;d++){ int di=dirs[d][0],dj=dirs[d][1]; float *L=malloc(sizeof(float)*(size_t)nx*ny*ne);
    for(int jj=0;jj<ny;jj++){ int j=dj>=0?jj:ny-1-jj; for(int ii=0;ii<nx;ii++){ int i=di>=0?ii:nx-1-ii; size_t o=(size_t)j*nx+i; const float*c=cost+o*ne; float*l=L+o*ne; int pi=i-di,pj=j-dj; if(pi<0||pj<0||pi>=nx||pj>=ny){ memcpy(l,c,sizeof(float)*ne); continue; } const float*q=L+((size_t)pj*nx+pi)*ne; float mn=1e9, w=fminf(g[o],g[(size_t)pj*nx+pi]), P2=p2*w, P1=p1*(0.4f+0.6f*w); for(int k=0;k<ne;k++) if(q[k]<mn) mn=q[k];
      for(int k=0;k<ne;k++){ float b=q[k]; if(k>0&&q[k-1]+P1<b) b=q[k-1]+P1; if(k<ne-1&&q[k+1]+P1<b) b=q[k+1]+P1; if(k>1&&q[k-2]+2.2f*P1<b) b=q[k-2]+2.2f*P1; if(k<ne-2&&q[k+2]+2.2f*P1<b) b=q[k+2]+2.2f*P1; if(mn+P2<b) b=mn+P2; l[k]=c[k]+b-mn; } } }
#pragma omp critical
    for(size_t a=0;a<(size_t)nx*ny*ne;a++) sum[a]+=L[a];
    free(L); }
}
