import random
# mass action: dv_i=-v_i(S-v_i); check survivor = v1*prod(1-vj/v1)
for n in (2,3,4,6):
  v=[random.uniform(.2,1) for _ in range(n)]; m=max(v); p=m
  k=v.index(m)
  for j in range(n):
    if j!=k: p*=1-v[j]/m
  w=v[:]
  def f(w):
    S=sum(w); return [-x*(S-x) for x in w]
  t=0;h=.01
  for _ in range(400000):
    a=f(w);b=f([x+h/2*y for x,y in zip(w,a)]);c=f([x+h/2*y for x,y in zip(w,b)]);d=f([x+h*y for x,y in zip(w,c)])
    w=[x+h/6*(q+2*r+2*s+u) for x,q,r,s,u in zip(w,a,b,c,d)]
    if sum(w)-w[k]<1e-13: break
  print(n,"ode",w[k],"product",p,"rest",max(0,2*m-sum(v)))
