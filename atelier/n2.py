from sonlib import *
s=Son(52);R=s.R
for c in(0,1):s.o[:,c]+=s.b((f/(f+35))/(1+(f/150)**2))*s.lent(9,.6,1)*.030+s.b((f/(f+150))/(1+(f/480)**2)**1.4)*s.lent(5,.4,1)*.008
def bulles(t0,k,g,p):
    for i in range(k):
        d=R.uniform(.05,.13);t,u=T(d);f0=R.uniform(350,1100);s.pose(np.sin(2*np.pi*np.cumsum(f0*(1+.6*u))/sr)*np.sin(np.pi*u)**.6*np.exp(-u*2.5),t0+R.exponential(.09)*i,g*R.uniform(.4,1),p+R.normal()*.08)
t=5.
while t<D-6:bulles(t,R.integers(6,22),.007,R.uniform(.3,1.25));t+=R.uniform(9,26)
for t0,k in((26,0),(47,1),(83,2),(149,1),(178,0),(207,2),(264,0),(299,1),(334,2),(381,0)):
    b=R.uniform(.85,1.1);s.pose(chant([6,4.6,7][k],[lambda u:b*(135+95*np.sin(np.pi*u)**2),lambda u:b*(230-120*u**.7),lambda u:b*(98+70*u+60*np.exp(-((u-.75)/.14)**2))][k],((1,1),(2,.34),(3,.14))),t0,.0060,R.uniform(.4,1.15))
N=[220,261.6,329.6,392,440,523.3]
t=12.
while t<D-9: # resonances cristallines, tres douces
    t_,u=T(7);fr=N[R.integers(0,6)];s.pose(sum(a*np.sin(2*np.pi*fr*q*t_+k) for k,(q,a) in enumerate(((1,1),(2.001,.2),(1.003,.6))))*np.sin(np.pi*u)**2,t,.0019,R.uniform(.3,1.27));t+=R.uniform(10,24)
s.fin('s2/son.wav',2.2,1100,.15,1.0,.052)
