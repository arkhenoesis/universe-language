# four rim contacts on unit disc, concentric spot radius r, contrast m=(1-s)/(1+s) (m=1 void, m=-1 perfect metal). Rsheet=1 outside.
# rim potential for current in at a, out at b: pot(x) = (1/pi) sum_l g_l [cos l(x-a) - cos l(x-b)]/l, g=(1+m q)/(1-m q), q=r^(2l)
import math,random
random.seed(1)
def H(t,r,m,L=1200):
    s=-math.log(2*abs(math.sin(t/2)))
    l=1
    while l<L:
        q=r**(2*l)
        if q<1e-17: break
        s+=2*m*q/(1-m*q)*math.cos(l*t)/l; l+=1
    return s/math.pi
def trans(a,b,c,d,r,m): # current a->b, voltage d minus c
    f=lambda x:H(x-a,r,m)-H(x-b,r,m)
    return f(d)-f(c)
w={}
for m in (1,.5,-.5,-1):
    lo=9;hi=-9;mono=0
    for _ in range(250):
        p=sorted(random.uniform(0,2*math.pi) for _ in range(4))
        if min(p[1]-p[0],p[2]-p[1],p[3]-p[2],p[0]+2*math.pi-p[3])<.01: continue
        prev=1
        for r in (.3,.6,.8,.9,.97):
            R1=trans(p[0],p[1],p[2],p[3],r,m);R2=trans(p[1],p[2],p[3],p[0],r,m)
            v=math.exp(-math.pi*R1)+math.exp(-math.pi*R2)
            lo=min(lo,v);hi=max(hi,v)
            if (v-prev)*m>1e-10: mono+=1
            prev=v
    print('m',m,'min sum %.6f max sum %.6f'%(lo,hi),'steps against monotone:',mono)
