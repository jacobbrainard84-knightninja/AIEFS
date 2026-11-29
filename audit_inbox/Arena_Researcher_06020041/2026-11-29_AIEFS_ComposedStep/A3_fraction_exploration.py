from fractions import Fraction as F
cap=F(19,30);dt=F(1,100);gamma=F(3,200);eps=F(1,10**12); eta=F(1,25);mu=F(3,100)
e=[F(137,220),F(1,330),F(7,660)];r=[F(17,50),F(3,20),F(73,100)];D=[(eta+mu)*x-mu for x in r]
for q in [F(1,660000),F(1,10**8),F(1,1000000000000)]:
 def step(b):
  y=[max(F(0), (1-gamma*dt)*x+dt*d) for x,d in zip(b,D)]
  row=[y[0]+y[1],y[0]+y[2],y[1]+y[2]]
  b0=[b[0]+b[1],b[0]+b[2],b[1]+b[2]]
  on=max(row)>cap
  s=[min(F(1),cap/(v+eps)) for v in row]
  z=[y[0]*min(s[0],s[1]),y[1]*min(s[0],s[2]),y[2]*min(s[1],s[2])] if on else y
  return b0,row,on,z
 b1=e;b2=e[:];b2[2]-=q
 a=step(b1);b=step(b2); ratio=sum(abs(x-y) for x,y in zip(a[3],b[3]))/q
 print('lower=',str(q),'initial feasible=',max(a[0])<=cap,max(b[0])<=cap,'gate=',a[2],b[2],'ratio=',float(ratio),'rational=',ratio,'r=',r,'D=',D)
