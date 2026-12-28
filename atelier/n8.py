from sonlib import *
s=Son(68);R=s.R;s.vent(.011,.0012,8);s.bande(500,2600,.0055,5,.45)
for i in range(9): # grillons
    b=R.uniform(3300,5200);p=R.uniform(.3,1.27);v=R.uniform(.55,1.1);t=R.uniform(0,2);g=R.uniform(.0006,.0017)
    while t<D:
        t_,u=T(.26);s.pose(np.sin(2*np.pi*b*t_)*np.clip(np.sin(2*np.pi*3.99*t_*3),0,1)*np.sin(np.pi*u),t%D,g,p,False);t+=v*R.uniform(.92,1.1)+(R.uniform(3,14) if R.random()<.05 else 0)
for t0 in(18,71,133,190,251,300,362,404): # hibou
    p=R.uniform(.35,1.2);g=R.uniform(.004,.008);b=R.uniform(330,390)
    for dt,d in((0,.42),(.75,.20),(1.05,.20),(1.40,.75)):s.pose(chant(d,lambda u:b*(1-.05*u),((1,1),(2,.16),(3,.04)),.8),t0+dt,g,p)
for k in range(22): # bois qui grince et carillons de bambou
    t0=R.uniform(0,D);d=R.uniform(.7,1.5);t_,u=T(d);b=R.uniform(120,210);s.pose(np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.25*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*23*t_)),t0,.0010,R.uniform(.3,1.27))
for k in range(13):
    t0=R.uniform(0,D);p=R.uniform(.4,1.2);t1=t0
    for j in range(R.integers(3,7)):t1+=R.uniform(.12,.7);b=R.choice([392,440,523,587,659,784]);t_,u=T(.9);s.pose((np.sin(2*np.pi*b*t_)+.3*np.sin(2*np.pi*b*2.7*t_)*np.exp(-t_*12))*np.exp(-t_*7)*np.minimum(1,t_/.003),t1,R.uniform(.0025,.006),p)
s.fin('s8/son.wav',1.7,2400,.35,.8,.046)
