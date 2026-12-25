# obscuration of the sun at places, low-precision Meeus moon (about 0.01 deg); no measured data
import numpy as np
r=np.radians
def sun(T):
    M=357.52911+35999.05029*T; L=280.46646+36000.76983*T
    C=(1.914602-.004817*T)*np.sin(r(M))+.019993*np.sin(r(2*M))+.000289*np.sin(r(3*M))
    R=1.000001018*(1-.016708634**2)/(1+.016708634*np.cos(r(M+C)))
    return L+C-.00569, 0*T, R*149597870.7
def moon(T):
    Lp=218.3164477+481267.88123421*T; D=297.8501921+445267.1114034*T; M=357.5291092+35999.0502909*T
    Mp=134.9633964+477198.8675055*T; F=93.2720950+483202.0175233*T
    lt=[(0,0,1,0,6.288774,-20905.355),(2,0,-1,0,1.274027,-3699.111),(2,0,0,0,.658314,-2955.968),(0,0,2,0,.213618,-569.925),(0,1,0,0,-.185116,48.888),(0,0,0,2,-.114332,-3.149),(2,0,-2,0,.058793,246.158),(2,-1,-1,0,.057066,-152.138),(2,0,1,0,.053322,-170.733),(2,-1,0,0,.045758,-204.586),(0,1,-1,0,-.040923,-129.620),(1,0,0,0,-.034720,108.743),(0,1,1,0,-.030383,104.755),(2,0,0,-2,.015327,10.321),(0,0,1,2,-.012528,0),(0,0,1,-2,.010980,79.661),(4,0,-1,0,.010675,-34.782),(0,0,3,0,.010034,-23.210),(4,0,-2,0,.008548,-21.636),(2,1,-1,0,-.007888,24.208),(2,1,0,0,-.006766,30.824),(1,0,-1,0,-.005163,-8.379),(1,1,0,0,.004987,-16.675)]
    bt=[(0,0,0,1,5.128122),(0,0,1,1,.280602),(0,0,1,-1,.277693),(2,0,0,-1,.173237),(2,0,-1,1,.055413),(2,0,-1,-1,.046271),(2,0,0,1,.032573),(0,0,2,1,.017198),(2,0,1,-1,.009266),(0,0,2,-1,.008822),(2,-1,0,-1,.008216),(2,0,-2,-1,.004324)]
    l=Lp;R=385000.56;b=0
    for d,m,mp,f,s,c in lt: a=r(d*D+m*M+mp*Mp+f*F); l=l+s*np.sin(a); R=R+c*np.cos(a)
    for d,m,mp,f,s in bt: b=b+s*np.sin(r(d*D+m*M+mp*Mp+f*F))
    return l,b,R
def xyz(l,b,R,T):
    e=r(23.43929-.013004*T); l=r(l);b=r(b)
    x=R*np.cos(b)*np.cos(l);y=R*np.cos(b)*np.sin(l);z=R*np.sin(b)
    return np.array([x,y*np.cos(e)-z*np.sin(e),y*np.sin(e)+z*np.cos(e)])
def obs(jd0,lat,lon,h=.3):
    ut=jd0+np.arange(12,24.5,1/60)/24; T=(ut+70/86400-2451545)/36525
    g=280.46061837+360.98564736629*(ut-2451545)+lon; f=np.arctan(.99664719*np.tan(r(lat)))
    rc=6378.14*np.cos(f)+h*np.cos(r(lat)); rs=6378.14*.99664719*np.sin(f)+h*np.sin(r(lat))
    o=np.array([rc*np.cos(r(g)),rc*np.sin(r(g)),rs+0*g]); up=np.array([np.cos(r(lat))*np.cos(r(g)),np.cos(r(lat))*np.sin(r(g)),np.sin(r(lat))+0*g])
    S=xyz(*sun(T),T)-o; M=xyz(*moon(T),T)-o; ds=np.linalg.norm(S,axis=0);dm=np.linalg.norm(M,axis=0)
    alt=np.degrees(np.arcsin((S*up).sum(0)/ds)); a=np.arccos(np.clip((S*M).sum(0)/ds/dm,-1,1))
    rs_=np.arcsin(696000/ds); rm=np.arcsin(1737.4/dm)
    d=np.clip(a,1e-9,None); k=np.zeros_like(d)
    p=(d<rs_+rm)&(d>abs(rs_-rm)); 
    x=np.arccos(np.clip((d**2+rs_**2-rm**2)/(2*d*rs_),-1,1)); y=np.arccos(np.clip((d**2+rm**2-rs_**2)/(2*d*rm),-1,1))
    A=rs_**2*(x-np.sin(2*x)/2)+rm**2*(y-np.sin(2*y)/2); k[p]=(A/(np.pi*rs_**2))[p]
    k[d<=abs(rs_-rm)]=np.minimum(1,(rm/rs_)**2)[d<=abs(rs_-rm)]; k[alt<0]=0
    i=k.argmax(); return k[i],alt[i],12+i/60
P={'Bondville IL':(40.05,-88.37),'Table Mountain CO':(40.12,-105.24),'Desert Rock NV':(36.62,-116.02),'Fort Peck MT':(48.31,-105.10),'Goodwin Creek MS':(34.25,-89.87),'Penn State PA':(40.72,-77.93),'Sioux Falls SD':(43.73,-96.62),'check Dallas TX (total 2024)':(32.78,-96.80),'check Albuquerque NM (ring 2023)':(35.08,-106.65)}
E0={'2017-08-21':2457986.5,'2023-10-14':2460231.5,'2024-04-08':2460408.5}
for n,(a,b) in P.items(): print('%-34s'%n,' | '.join('%s cover %3.0f%% sun height %2.0f at %.1f UT'%(e,100*k,al,h) for e,(k,al,h) in ((e,obs(j,a,b)) for e,j in E0.items())))
