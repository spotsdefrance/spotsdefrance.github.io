from sonlib import *
s=Son(63);R=s.R
for c in(0,1):s.o[:,c]+=s.b((f/(f+28))/(1+(f/110)**2))*s.lent(6,.5,1)*.034+s.b((f/(f+120))/(1+(f/420)**2)**1.3)*s.lent(.7,.6,1)*.010+s.b((f/(f+900))/(1+(f/3500)**2))*s.lent(.4,.4,1)*.0022
t=0.
while t<D: # crepitement et bulles de lave
    t+=R.exponential(.35);d=R.uniform(.05,.22);t_,u=T(d);fr=R.uniform(60,240);s.pose(np.sin(2*np.pi*fr*(1+.5*u)*t_)*np.sin(np.pi*u)*np.exp(-u*3)+.12*R.normal(size=len(u))*np.exp(-u*9),t%D,min(.03,.003*R.pareto(1.9)+.002),R.uniform(.3,1.27),False)
for t0 in(37,104,171,236,298,365): # grondements lointains
    d=R.uniform(6,9);t_,u=T(d);x=np.fft.irfft(np.fft.rfft(R.normal(size=len(u)))/(1+(np.fft.rfftfreq(len(u),1/sr)/65)**4),len(u));s.pose(x/x.std()*np.sin(np.pi*u**.5)**2,t0,.012,R.uniform(.5,1.1))
for t0 in(22,66,139,205,262,331,395):
    for k in range(R.integers(2,4)):b=R.uniform(.9,1.1);s.pose(chant(1.1,lambda u:b*(900+500*np.sin(np.pi*u)**2-260*u+22*np.sin(2*np.pi*7*u)),((1,1),(2,.25),(3,.1))),t0+k*1.5,.0026,R.uniform(.35,1.2))
s.fin('s3/son.wav',1.9,1600,.12,.9,.052)
