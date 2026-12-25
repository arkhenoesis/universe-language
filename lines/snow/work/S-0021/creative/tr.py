import random,statistics as s
random.seed(1)
# two opposing crowds, net zero; strangers vs one conductor per side
for n in(50,200,800):
  f=lambda:sum(random.random()<.5 for _ in range(n))
  a=[f()-f() for _ in range(1500)]
  b=[n*.5*(random.gauss(1,.1)-random.gauss(1,.1)) for _ in range(1500)]
  print(n,round(s.pstdev(a),1),round(s.pstdev(b),1))
