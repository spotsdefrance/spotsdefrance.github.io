from sonlib import *
s=Son(1818);R=s.R;s.vent(.0060,.0005,12)
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))**1.5/(1+(q/hi)**2)**p,m);return x/x.std()
# filet d'eau qui passe les petites ecluses : deux sources, a gauche proche, a droite plus loin
def filet(dt,b0,b1,g0,g1,p,loin):
    t=0.
    while t<D:
        t+=R.exponential(dt);d=R.uniform(.04,.13);t_,u=T(d);b=R.uniform(b0,b1);s.pose(np.sin(2*np.pi*b*(1+R.uniform(.2,.7)*u)*t_)*np.sin(np.pi*u)*np.exp(-u*2.2),t%D,R.uniform(g0,g1),p+R.uniform(-.16,.16),loin)
filet(.085,420,1250,.0006,.0030,.45,False);filet(.13,350,900,.0006,.0026,1.15,True)
for c in(0,1):s.o[:,c]+=s.b((f/(f+500))**2/(1+(f/1700)**2)**1.4)*s.lent(9,.6,1)*(.0036 if c==0 else .0026)
# clapot lent contre le quai et les barques
t=0.
while t<D:d=R.uniform(2.4,4.6);t_,u=T(d);s.pose(filtre(len(u),170,900)*np.sin(np.pi*u**.6)**2,t%D,R.uniform(.0030,.0072),R.uniform(.35,1.2));t+=R.uniform(2.2,4.6)
# flamants : murmure de la colonie, voix basses et nasales, loin
def flam(t0,b,g,p,d):
    def fr(u):return b*(.93+.13*np.sin(np.pi*u))
    t_,u=T(d);ph=2*np.pi*np.cumsum(fr(u))/sr;x=sum(a*np.sin(k*ph+k*k) for k,a in((1,.55),(2,1),(3,.7),(4,.4),(5,.18)))*(1+.5*np.sin(2*np.pi*31*t_))*np.sin(np.pi*u)**.9;s.pose(x,t0,g,p)
n_=0
for k in range(34):
    c0=(k+R.uniform(0,1))*D/34;p=R.uniform(.2,1.05)
    for j in range(R.integers(4,13)):
        q=c0+R.uniform(0,7);b=R.uniform(150,235)
        for l in range(R.integers(1,4)):flam((q+l*R.uniform(.2,.28))%D,b*R.uniform(.96,1.04),R.uniform(.0003,.0011),np.clip(p+R.uniform(-.25,.25),.1,1.4),R.uniform(.10,.19))
# passage du vol vers 58 s, battements doux
for base in(58,298):
    for j in range(40):u=R.random();flam((base+6+u*40)%D,R.uniform(190,260),.0013*np.sin(np.pi*u)**1.4+.0001,.25+1.0*u,R.uniform(.12,.2))
# rateau qui tire le sel : raclements lents, reguliers, tres loin
for t0 in(22,132,238,345):
    for j in range(R.integers(6,10)):
        d=R.uniform(1.1,1.6);t_,u=T(d);s.pose(filtre(len(u),900,2600,1.5)*np.sin(np.pi*u**.75)**1.6*(.8+.2*np.sin(2*np.pi*13*t_)),t0+j*3.1+R.uniform(-.2,.2),.0019,1.02)
# echasses et petits limicoles : sifflets doux deux notes
for k in range(20):
    t0=(k+R.uniform(.05,.9))*D/20;p=R.uniform(.2,1.35);b=R.uniform(1500,2100);g=R.uniform(.0006,.0015)
    for j in range(R.integers(2,5)):
        for z,(m,d) in enumerate(((1.,.13),(1.22,.20))):s.pose(chant(d,lambda u:b*m*(1+.05*np.sin(np.pi*u)),((1,1),(2,.06)),1.1),t0+j*.72+z*.17,g*(1-.12*j),p)
# linge, bois des pontons
for k in range(18):d=R.uniform(.6,1.2);t_,u=T(d);b=R.uniform(95,150);x=np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.25*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*15*t_));X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);s.pose(np.fft.irfft(X/(1+(q/600)**2),len(x)),R.uniform(0,D),R.uniform(.0008,.0016),R.uniform(.4,1.2))
# carillon de la ville de sel : verre grave, trois notes, tres loin
def carillon(b,t,g,p,d=8.):t_,u=T(d);s.pose(sum(a*np.sin(2*np.pi*b*q*t_)*np.exp(-t_*k) for q,a,k in((1,1,.55),(2.01,.35,.9),(2.99,.18,1.5),(4.2,.06,2.6)))*np.minimum(1,t_/.02)*np.minimum(1,(d-t_)/1.5),t,g,p)
for t0 in(10,118,214,322):
    for j,b in enumerate(R.permutation((349.2,440.,523.3,392.,293.7))[:4]):carillon(b,t0+j*2.3+R.uniform(-.1,.1),.0026*R.uniform(.7,1),.98)
s.fin('s18/son.wav',2.0,2300,.4,.75,.047)
