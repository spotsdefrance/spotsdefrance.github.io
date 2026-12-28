from sonlib import *
s=Son(66);R=s.R;s.vent(.016,.0035,9)
for c in(0,1):s.o[:,c]+=s.b((f/(f+40))/(1+(f/130)**2))*s.lent(8,.4,1)*.012
for k in range(60): # tintements de glace
    t0=R.uniform(0,D);b=R.choice([1046.5,1174.7,1318.5,1568,1760,2093])*R.uniform(.998,1.002);d=R.uniform(2.5,5);t_,u=T(d);x=sum(a*np.sin(2*np.pi*b*q*t_)*np.exp(-t_*g) for q,a,g in((1,1,1.1),(2.76,.35,2.2),(5.4,.12,4.)))*np.minimum(1,t_/.004);s.pose(x,t0,R.uniform(.0012,.0032),R.uniform(.3,1.27))
for k in range(26): # craquements sourds du glacier
    t0=R.uniform(0,D);d=R.uniform(.8,2.2);t_,u=T(d);b=R.uniform(55,120);s.pose(np.sin(2*np.pi*b*(t_-.12*t_**2))*np.exp(-u*5)+.25*np.interp(t_,np.linspace(0,d,int(d*900)),R.normal(size=int(d*900)))*np.exp(-u*14),t0,R.uniform(.006,.014),R.uniform(.3,1.27))
t=0.
while t<D:t+=R.exponential(1.3);t_,u=T(.10);s.pose(np.sin(2*np.pi*R.uniform(900,1900)*(1+.35*u)*t_)*np.sin(np.pi*u)*np.exp(-u*4),t%D,R.uniform(.001,.0035),R.uniform(.3,1.27))
s.fin('s6/son.wav',2.6,2600,.2,1.0,.050)
