from sonlib import *
s=Son(74);R=s.R;TT=np.arange(n)/sr
s.bande(300,1400,.0040,6,.5)
for c in(0,1):
    for fr,w,p,g in((3900,70,2.3,.0030),(4450,80,1.7,.0024),(2650,50,.9,.0017)):q=np.round(p*D)/D;s.o[:,c]+=s.b(np.exp(-((f-fr-c*30)/w)**2))*np.clip(np.sin(2*np.pi*q*TT+c*1.1),0,1)**.6*s.lent(10,.1,1)*g
    s.o[:,c]+=s.b((f/(f+500))**2/(1+(f/2200)**2))*s.lent(.35,.5,1)*.0022
N=[261.6,293.7,349.2,392,440,523.3,587.3,698.5];t=3.
while t<D-7: # notes de champignons, comme des gouttes
    for k in range(R.integers(1,5)):
        t_,u=T(3.5);fr=N[R.integers(0,8)]*R.choice([1,2],p=[.7,.3]);s.pose((np.sin(2*np.pi*fr*t_)*np.exp(-t_/.55)+.3*np.sin(2*np.pi*fr*2.01*t_)*np.exp(-t_/.25))*(1-np.exp(-t_/.004)),t+k*R.uniform(.25,.8),R.uniform(.0025,.0060),R.uniform(.3,1.27))
    t+=R.uniform(6,16)
t=8.
while t<D-3: # grenouilles
    for k in range(R.integers(3,7)):t_,u=T(.16);fr=R.uniform(520,560);s.pose(np.sin(2*np.pi*fr*t_)*(.5+.5*np.sin(2*np.pi*58*t_))*np.sin(np.pi*u)**.7,t+k*.42,.0028,R.choice([.45,1.1]))
    t+=R.uniform(14,34)
for t0 in(33,121,214,287,369):
    for k in range(3):s.pose(chant(.6,lambda u:430-40*u,((1,1),(2,.12))),t0+[0,.75,1.05][k],.0045,.95)
s.fin('s4/son.wav',2.4,2600,.2,.95,.045)
