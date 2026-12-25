/* own re-writing of the printed rule (PNAS 2021 eq. 1-3), NOT the authors' program.
 E=-(c/N) sum_{i<j} J s_i s_j, J=cos(pi (|th|/pi)^nu); Metropolis at temperature T;
 step = (1/N) sum s_i p_i ; goal vector i turned by fixed gaussian error dev (rad) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s=88172645463325252ULL; static double U(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*0x1p-53;}
static double G(){double u=U()+1e-300,v=U();return sqrt(-2*log(u))*cos(2*M_PI*v);}
int main(int c,char**a){ /* angle R nu Teff flips dev arrive runs k0 */
 double ang=atof(a[1])*M_PI/180,R=atof(a[2]),nu=atof(a[3]),T=atof(a[4]);int fl=atoi(a[5]);double dev=atof(a[6]),ar=atof(a[7]);int runs=atoi(a[8]);
 enum{N=60};int hit[4]={0};s+=atoi(a[9])*7919ULL;for(int i=0;i<50;i++)U();
 double cx[3],cy[3];for(int k=0;k<3;k++){cx[k]=R*cos((k-1)*ang);cy[k]=R*sin((k-1)*ang);}
 for(int r=0;r<runs;r++){double x=U()-.5,y=U()-.5,d[N],th[N];int on[N];for(int i=0;i<N;i++){d[i]=dev*G();on[i]=U()<.5;}
  int done=3;for(int t=0;t<100000;t++){
   for(int i=0;i<N;i++)th[i]=atan2(cy[i%3]-y,cx[i%3]-x)+d[i];
   for(int f=0;f<fl;f++){int i=U()*N;double h=0;for(int j=0;j<N;j++)if(j!=i&&on[j]){double q=fabs(remainder(th[i]-th[j],2*M_PI));h+=cos(M_PI*pow(q/M_PI,nu));}
     double dE=(on[i]?1:-1)*h/N;if(dE<=0||U()<exp(-dE/T))on[i]^=1;}
   double vx=0,vy=0;for(int i=0;i<N;i++)if(on[i]){vx+=cos(th[i]);vy+=sin(th[i]);}x+=vx/N;y+=vy/N;
   int k;for(k=0;k<3;k++)if(hypot(cx[k]-x,cy[k]-y)<ar)break;if(k<3){done=k;break;}}
  hit[done]++;}
 int n=hit[0]+hit[1]+hit[2];double m=n?(double)hit[1]/n:0;
 printf("ang %s R %s nu %s T %s flips %s dev %s arr %s: L %d M %d R %d none %d  middle %.3f +- %.3f\n",a[1],a[2],a[3],a[4],a[5],a[6],a[7],hit[0],hit[1],hit[2],hit[3],m,sqrt(m*(1-m)/(n?n:1)));}
