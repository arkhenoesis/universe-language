/* Real sizes, star distance, 3 kinds, scale-free rules. For each ordered pair (k,l), k != l:
   (k,r)+(l,s): if r >= tau*s keep kind k, size r*g(tau*s/r); else kind l, size s*g'(r/(tau*s)). g runs from 1 to h in C straight pieces.
   comm=1: free of order. opp=1: kinds a and b each cancel exactly against kind c at the switch (so every value has an opposite). start=1: near the half rule.
   Minimises the worst defect: annealing, worst case by random draws plus climbing on a pool of hard triples. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MC 4
static unsigned long long S; static double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1.0/9007199254740992.0);} static double G(){return sqrt(-2*log(U()+1e-300))*cos(6.283185307179586*U());}
typedef struct{double tau[3][3],h[3][3][2][MC+1];}R; static int C, OP=0;
static inline double lin(const double*h,double x){double y=x*C;int i=(int)y;if(i>=C)return h[C];y-=i;return h[i]*(1-y)+h[i+1]*y;}
static inline void add(const R*q,int k,double r,int l,double s,int*m,double*t){ if(r<=0){*m=l;*t=s;return;} if(s<=0){*m=k;*t=r;return;} if(k==l){*m=k;*t=r+s;return;}
  double z=q->tau[k][l]*s; if(r>=z){*m=k;*t=r*lin(q->h[k][l][0],z/r);}else{*m=l;*t=s*lin(q->h[k][l][1],r/z);} }
static double def(const R*q,const int*k,const double*r){int m,u,v;double t,a,b; add(q,k[0],r[0],k[1],r[1],&m,&t);add(q,m,t,k[2],r[2],&u,&a); add(q,k[1],r[1],k[2],r[2],&m,&t);add(q,k[0],r[0],m,t,&v,&b); return (u==v?fabs(a-b):a+b)/(r[0]+r[1]+r[2]);}
typedef struct{int k[3];double r[3],d;}T;
#define NP 60
static T pool[NP]; static int np=0; static int cmp(const void*a,const void*b){double x=((T*)a)->d,y=((T*)b)->d;return x<y?1:x>y?-1:0;}
static double worst(const R*q,int draws,int climb,double stop,T*out,int keep){ static T c[27*8+NP]; int n=0; double top=0;
  for(int i=0;i<np;i++){T t=pool[i];t.d=def(q,t.k,t.r);if(t.d>top)top=t.d;c[n++]=t;} if(top>stop)return top;
  for(int w=0;w<27;w++){int k[3]={w/9,w/3%3,w%3};if(k[0]==k[1]&&k[1]==k[2])continue; T b[8];int nb=0;
    for(int i=0;i<draws;i++){T t;memcpy(t.k,k,sizeof k);for(int j=0;j<3;j++)t.r[j]=exp(1.2*G());t.d=def(q,t.k,t.r); if(nb<8)b[nb++]=t;else{int j=0;for(int e=1;e<8;e++)if(b[e].d<b[j].d)j=e;if(t.d>b[j].d)b[j]=t;}}
    for(int i=0;i<nb;i++)c[n++]=b[i];}
  qsort(c,n,sizeof(T),cmp); int m=n<keep?n:keep;
  for(int i=0;i<m;i++){double h=.3;for(int s=0;s<climb;s++){T t=c[i];for(int j=0;j<3;j++)t.r[j]*=exp(h*G());t.d=def(q,t.k,t.r);if(t.d>c[i].d)c[i]=t;h*=pow(1e-5,1.0/climb);} if(c[i].d>top){top=c[i].d;if(top>stop)break;}}
  if(out){qsort(c,m,sizeof(T),cmp);memcpy(out,c,sizeof(T)*(m<NP?m:NP));} return top;}
static void zero(R*q){if(OP)for(int k=0;k<3;k++)for(int l=0;l<3;l++)if(k!=l&&(k==2||l==2))q->h[k][l][0][C]=q->h[k][l][1][C]=0;}
static void copysym(R*q){for(int k=0;k<3;k++)for(int l=0;l<k;l++){q->tau[k][l]=1/q->tau[l][k];memcpy(q->h[k][l][0],q->h[l][k][1],sizeof q->h[0][0][0]);memcpy(q->h[k][l][1],q->h[l][k][0],sizeof q->h[0][0][0]);}}
int main(int a,char**v){int comm=atoi(v[1]);C=atoi(v[2]);int seeds=atoi(v[3]);long it=atol(v[4]); double K=atof(v[5]);OP=atoi(v[6]);int st=atoi(v[7]);
 for(int sd=1;sd<=seeds;sd++){S=88172645463325252ULL+1000003ULL*sd;for(int i=0;i<20;i++)U(); R p;np=0;
  for(int k=0;k<3;k++)for(int l=0;l<3;l++)if(k!=l){p.tau[k][l]=exp(.7*G());for(int e=0;e<2;e++){double h=.7*U();for(int i=0;i<=C;i++)p.h[k][l][e][i]=1+(h-1)*i/C;}}
  if(st)for(int k=0;k<3;k++)for(int l=0;l<3;l++)if(k!=l){double x=.15;p.tau[k][l]=(k==2?.5:l==2?2:1)*exp(x*G());for(int e=0;e<2;e++)for(int i=1;i<=C;i++)p.h[k][l][e][i]=fmax(0,1-(k==2||l==2?1.:.5)*i/C+x*G());}
  zero(&p); if(comm)copysym(&p); double f=worst(&p,300,60,9,pool,NP);np=NP; R b=p;double fb=f;
  for(long i=0;i<it;i++){double w=.25*pow(.004,(double)i/it),te=.02*pow(.002,(double)i/it); R q=p;
   for(int k=0;k<3;k++)for(int l=0;l<3;l++)if(k!=l&&(!comm||k<l)){ if(U()<.3)q.tau[k][l]*=exp(w*G()); for(int e=0;e<2;e++)for(int j=1;j<=C;j++)if(U()<.3){q.h[k][l][e][j]=fmax(0,q.h[k][l][e][j]+w*G());} if(q.tau[k][l]>K)q.tau[k][l]=K;if(q.tau[k][l]<1/K)q.tau[k][l]=1/K;}
   zero(&q); if(comm)copysym(&q); double lim=f-te*log(U()+1e-300); T o[NP]; double e=worst(&q,60,40,lim,o,40); if(e<=lim){ e=fmax(e,worst(&q,250,60,lim,o,40)); } if(e<=lim){ T o2[NP]; memcpy(o2,o,sizeof o); p=q;f=e; for(int j=0;j<40;j++)pool[(j+NP-40)]=o2[j]; for(int j=0;j<NP-40;j++)if(U()<.1)pool[j]=o2[j]; if(f<fb){fb=f;b=p;} } }
  np=0; double z=worst(&b,200000,3000,9,pool,NP); printf("opposites %d start %d order-free %d corners %d seed %d: worst defect %.4f\n",OP,st,comm,C,sd,z);
  for(int k=0;k<3;k++)for(int l=0;l<3;l++)if(k!=l&&(!comm||k<l)){printf("   %c+%c switch %.3f  keep first:",'a'+k,'a'+l,b.tau[k][l]);for(int i=0;i<=C;i++)printf(" %.3f",b.h[k][l][0][i]);printf("  keep second:");for(int i=0;i<=C;i++)printf(" %.3f",b.h[k][l][1][i]);puts("");}
  printf("   hardest: %c%.3f %c%.3f %c%.3f\n",'a'+pool[0].k[0],pool[0].r[0]/(pool[0].r[0]+pool[0].r[1]+pool[0].r[2]),'a'+pool[0].k[1],pool[0].r[1]/(pool[0].r[0]+pool[0].r[1]+pool[0].r[2]),'a'+pool[0].k[2],pool[0].r[2]/(pool[0].r[0]+pool[0].r[1]+pool[0].r[2])); fflush(stdout);} }
