from sonlib import *
s=Son(1414);R=s.R;s.vent(.0085,.0010,9)
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))/(1+(q/hi)**2)**p,m);return x/x.std()
# rumeur du marche, sans mots : souffles voises tres filtres, loin en contrebas
for c in(0,1):s.o[:,c]+=s.b((f/(f+170))**2/(1+(f/520)**2)**1.6)*s.lent(3.5,.5,1)*.0052
t=0.
while t<D:
    t+=R.exponential(.55);d=R.uniform(.16,.42);t_,u=T(d);b=R.choice((R.uniform(100,150),R.uniform(170,240)));ph=2*np.pi*np.cumsum(b*(1+.10*np.sin(np.pi*u*R.uniform(.6,1.6))))/sr;F1=R.uniform(330,650);x=sum(np.sin(k*ph+k)*np.exp(-((k*b-F1)/230)**2) for k in range(1,9));s.pose(x*np.sin(np.pi*u)**1.4,t%D,R.uniform(.0006,.0019),R.uniform(.45,1.35))
for k in range(26): # toiles qui claquent doucement
    d=R.uniform(.5,1.3);t_,u=T(d);e=np.sin(np.pi*u)**2*(.55+.45*np.sin(2*np.pi*(7+3*R.random())*t_+3*np.sin(9*t_)));s.pose(filtre(len(u),120,650)*e,(k+R.uniform(0,.9))*D/26,R.uniform(.0025,.0055),R.uniform(.3,1.3),False)
def goutt(dt,b0,b1,g0,g1,p0,p1): # vasque de la terrasse voisine
    t=0.
    while t<D:
        t+=R.exponential(dt);d=R.uniform(.03,.09);t_,u=T(d);b=R.uniform(b0,b1);s.pose(np.sin(2*np.pi*b*(1+.5*u)*t_)*np.sin(np.pi*u)*np.exp(-u*2.6),t%D,R.uniform(g0,g1),R.uniform(p0,p1),False)
goutt(.075,520,1500,.0008,.0030,.25,.70)
for c in(0,1):s.o[:,c]+=s.b((f/(f+700))**2/(1+(f/2300)**2)**1.6)*s.lent(8,.7,1)*(.0016,.0009)[c]
for k in range(21): # tourterelles
    t0=(k+R.uniform(.05,.8))*D/21;p=R.uniform(.25,1.32);g=R.uniform(.0016,.0040);b=R.uniform(440,520)
    for j in range(R.integers(2,5)):
        for dt,d,h in((0,.22,1.),(.34,.62,1.10),(1.12,.34,.96)):s.pose(chant(d,lambda u:b*h*(1+.05*np.sin(np.pi*u)),((1,1),(2,.07)),.9)*(1+.18*np.sin(2*np.pi*27*T(d)[0])),t0+j*2.0+dt,g*(1-.12*j),p)
def corde(b,d,g,t0,p): # luth lointain, corde pincee
    t_,u=T(d);x=sum(np.sin(2*np.pi*b*k*(1+.0004*k*k)*t_+k)*np.exp(-t_*(1.1+.75*k))/k**1.15*abs(np.sin(np.pi*k*.21)) for k in range(1,9))*np.minimum(1,t_/.004)*np.minimum(1,(d-t_)/.3);s.pose(x,t0,g,p)
G=[146.83,155.56,185.0,196.0,220.0,233.08,261.63,293.66,311.13] # phrases improvisees, tres espacees
for k in range(12):
    t0=(k+R.uniform(.1,.4))*D/12;i=int(R.integers(3,7));q=t0
    for j in range(R.integers(5,11)):
        corde(G[i],3.2,R.uniform(.0028,.0050),q,1.02)
        if R.random()<.22:corde(G[max(0,i-1)],1.5,.0020,q-.13,1.02)
        q+=R.choice((.42,.84,.84,1.26,1.7));i=int(np.clip(i+R.choice((-2,-1,-1,1,1,2)),0,8))
    corde(G[0]*(1 if k%2 else .5)*1.,5.,.0055,q+.3,1.02)
for k in range(16): # chaudronnier et clochettes, tout au bout de la rue
    t0=R.uniform(0,D);p=R.uniform(.5,1.3);b=R.uniform(1100,1900)
    for j in range(R.integers(3,7)):t_,u=T(.35);s.pose((np.sin(2*np.pi*b*t_)+.5*np.sin(2*np.pi*b*1.71*t_))*np.exp(-t_*17)*np.minimum(1,t_/.002),t0+j*.36+R.uniform(-.02,.02),R.uniform(.0004,.0010),p)
s.fin('s14/son.wav',1.7,2100,.35,.75,.047)
