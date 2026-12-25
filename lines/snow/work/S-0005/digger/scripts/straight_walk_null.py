# nearest-post null: straight walk from the origin in a uniformly random heading; first post whose disc (radius a) is touched
import math
for ang,R in ((35,3),(30,5),(40,5),(120,5)):
    for a in (0.1,0.5,0.8,1.0):
        n=[0,0,0]; M=360000
        for i in range(M):
            h=2*math.pi*(i+.5)/M; best=None
            for k in (-1,0,1):
                t=k*math.radians(ang)-h; c=R*math.cos(t); s=R*abs(math.sin(t))
                if c>0 and s<a:
                    d=c-math.sqrt(a*a-s*s)
                    if best is None or d<best[0]: best=(d,k+1)
            if best: n[best[1]]+=1
        T=sum(n); print(ang,R,a,'hit any %.3f middle share %.3f'%(T/M,n[1]/T))
