from sonlib import *
s=Son(85);s.vent(.018,.0045,9);R=s.R;s.bande(250,900,.0045,8,.5)
for t0 in(16,49,88,133,170,219,258,301,344,390):
    b=R.uniform(.85,1.1);k=R.integers(0,3);s.pose(chant([7,5.5,8][k],[lambda u:b*(92+46*np.sin(np.pi*u)**2),lambda u:b*(140-58*u**.7),lambda u:b*(74+44*u)][k],((1,1),(2,.5),(3,.28),(4,.14),(5,.06))),t0,.0075,R.uniform(.45,1.1))
for t0 in np.arange(28,D-8,53.): # cloche du village
    for k in range(2):t_,u=T(5);s.pose(sum(a*np.exp(-t_/d)*np.sin(2*np.pi*587*q*t_) for q,a,d in((.5,.4,2),(1,1,1.5),(1.19,.4,1.1),(2,.3,.7),(2.74,.12,.4))),t0+k*1.9,.0030,.8)
t=6.
while t<D-3:
    for k in range(R.integers(2,7)):d=R.uniform(.09,.2);b=R.uniform(2300,3600);s.pose(chant(d,lambda u:b*(1+.18*np.sin(np.pi*u)-.1*u),((1,1),(2,.1)),.8),t+k*.19,R.uniform(.0014,.0034),R.uniform(.35,1.2))
    t+=R.uniform(5,17)
s.fin('s5/son.wav',2.0,2200,.18,.9,.046)
