/* Computer river, miles 0-240, cells of 1 mile, 200 steps a day. dA/dt + dQ/dx = side water; d(A(C+S))/dt + d(QC)/dx = d(A K dC/dx)/dx + side salt.
 A = A0 + a Q^b (A0: pools). S: salt held at the banks/in the bed, changing with C at rate k, share sh.
 in: n days, daily arrays; out: daily means of Q and C in chosen cells. flows in 1000 cfs, miles, days; salt flux in uS * kcfs. */
#include <math.h>
#include <stdlib.h>
#define NX 241
static double lim(double a,double b){return a*b<=0?0:2*a*b/(a+b);}
void run(int n,const double*q0,const double*c0,double daily,const double*A0,const double*a,double b,double K,
 const double*in,const double*tq,double tc,double sh,double kex,int ng,const int*g,double*oq,double*oc){
 double A[NX],Q[NX],M[NX],C[NX],S[NX],F[NX+1]; int ns=200; double dt=1.0/ns;
 for(int i=0;i<NX;i++){Q[i]=q0[0];A[i]=A0[i]+a[i]*pow(Q[i],b);C[i]=c0[0]+60;S[i]=C[i];M[i]=A[i]*C[i];}
 for(int d=0;d<n;d++){for(int j=0;j<ng;j++){oq[d*ng+j]=0;oc[d*ng+j]=0;}
  for(int s=0;s<ns;s++){double h=(s+.5)*dt; int e=h<.5?(d?d-1:0):(d<n-1?d+1:d); double w=fabs(h-.5);
   /* the day's mean is kept by a flat day with soft edges */
   double sm=w>.4?(w-.4)/.2:0; double qi=q0[d]*(1-sm)+q0[e]*sm; double ci=c0[d]*(1-w)+c0[e]*w;
   qi*=1+daily*sin(6.283185307*(h-.33));
   F[0]=qi*ci;
   for(int i=0;i<NX;i++){double dl=i<NX-1&&i>0?lim(C[i]-C[i-1],C[i+1]-C[i]):0; double cr=dt*Q[i]/A[i];
     F[i+1]=Q[i]*(C[i]+.5*(1-cr)*dl)-(i<NX-1?.5*(A[i]+A[i+1])*K*(C[i+1]-C[i]):0);}
   double up=qi;
   for(int i=0;i<NX;i++){double qs=i==61?tq[d]:0; double ql=Q[i]; A[i]+=dt*(up-ql+qs); M[i]+=dt*(F[i]-F[i+1]+in[i]+qs*tc);
     up=ql;}
   for(int i=0;i<NX;i++){double r=(A[i]-A0[i])/a[i]; Q[i]=r>1e-6?pow(r,1/b):1e-3; C[i]=M[i]/A[i];
     if(sh>0){double x=kex*dt*(C[i]-S[i]); S[i]+=x/ sh; M[i]-=x*A[i]; C[i]=M[i]/A[i];}}
   for(int j=0;j<ng;j++){oq[d*ng+j]+=Q[g[j]]*dt;oc[d*ng+j]+=C[g[j]]*dt;}}}}
