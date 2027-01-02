from sonlib import *
s=Son(1919);R=s.R;s.vent(.0040,.0002,12)
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))**1.5/(1+(q/hi)**2)**p,m);return x/x.std()
# pluie fine : nappe douce sur les feuilles, lente respiration ; plus loin la vallee
for c in(0,1):
    s.o[:,c]+=s.b((f/(f+700))**1.6/(1+(f/3600)**2)**1.35)*s.lent(13,.62,1)*.0125
    s.o[:,c]+=s.b((f/(f+220))**1.5/(1+(f/900)**2)**1.3)*s.lent(21,.7,1)*.0080
def goutte(dt,b0,b1,g0,g1,p0,p1,dec=6.,loin=False,d0=.03,d1=.08):
    t=0.
    while t<D:t+=R.exponential(dt);d=R.uniform(d0,d1);t_,u=T(d);b=R.uniform(b0,b1);s.pose(np.sin(2*np.pi*b*(1+.35*u)*t_)*np.exp(-u*dec)*np.minimum(1,t_/.0015)*(1-u),t%D,R.uniform(g0,1)**2*g1,R.uniform(p0,p1),loin)
goutte(.055,700,2600,.2,.0026,.1,1.47) # petites gouttes sur tuiles et feuilles
goutte(.9,420,900,.35,.0052,.25,.75,4.,False,.05,.12) # flaques
# le bord du toit qui s'egoutte : rythme presque regulier, dans une jarre
for p,per,b,g in((.35,1.9,560,.0068),(.55,2.7,690,.0050),(1.15,3.4,480,.0046)):
    t=R.uniform(0,2);
    while t<D:
        d=.22;t_,u=T(d);bb=b*R.uniform(.97,1.03);s.pose((np.sin(2*np.pi*bb*(1+.22*np.minimum(1,t_/.05))*t_)+.35*np.sin(2*np.pi*bb*2.3*t_))*np.exp(-t_*26)*np.minimum(1,t_/.002),t,g*R.uniform(.6,1),p,False);t+=per*R.uniform(.86,1.16)
# bec de bambou dans le bassin : filet clair
t=0.
while t<D:t+=R.exponential(.075);d=R.uniform(.035,.09);t_,u=T(d);b=R.uniform(520,1400);s.pose(np.sin(2*np.pi*b*(1+.5*u)*t_)*np.sin(np.pi*u)*np.exp(-u*2),t%D,R.uniform(.0006,.0024),R.uniform(.72,.98),False)
# le four : souffle grave et braises
for c,g in((0,.0030),(1,.0056)):s.o[:,c]+=s.b((f/(f+50))**2/(1+(f/210)**2)**1.5)*s.lent(3.,.5,1)*g
t=0.
while t<D:
    t+=R.exponential(1.1)
    for j in range(R.integers(1,5)):m=int(R.uniform(.004,.018)*sr);x=filtre(max(m,64),900,4200)*np.exp(-np.linspace(0,5,max(m,64)));s.pose(x,(t+j*R.uniform(.02,.16))%D,R.uniform(.0006,.0030),1.15,False)
# cascade du volcan et riviere, tres loin
for c in(0,1):s.o[:,c]+=s.b((f/(f+110))**1.5/(1+(f/420)**2)**1.4)*s.lent(17,.8,1)*(.0050 if c else .0036)
# clochettes a vent sous l'auvent : ceramique, rares
GA=(587.3,659.3,784.,880.,1046.5)
for k in range(22):
    t0=(k+R.uniform(.05,.85))*D/22;q=t0
    for j in range(R.integers(1,5)):b=R.choice(GA);t_,u=T(1.6);s.pose((np.sin(2*np.pi*b*t_)+.30*np.sin(2*np.pi*b*2.71*t_)*np.exp(-t_*9)+.12*np.sin(2*np.pi*b*4.9*t_)*np.exp(-t_*20))*np.exp(-t_*4.2)*np.minimum(1,t_/.002),q,R.uniform(.0009,.0024),.30);q+=R.uniform(.25,1.2)
# gros gong de la colline, une fois par passage
for t0 in(66,276):
    for j in range(3):t_,u=T(11.);b=98.;s.pose(sum(a*np.sin(2*np.pi*b*q*t_+q)*np.exp(-t_*k) for q,a,k in((1,1,.32),(1.51,.5,.5),(2.02,.45,.7),(2.74,.25,1.1),(3.76,.12,1.8)))*np.minimum(1,t_/.03)*np.minimum(1,(11-t_)/2),t0+j*8.5,.0050,.66)
# oiseaux sous la pluie, rares : trois notes basses flutees
for k in range(15):
    t0=(k+R.uniform(.1,.9))*D/15;p=R.uniform(.2,1.35);b=R.uniform(780,1180);g=R.uniform(.0007,.0016)
    for j,(m_,d) in enumerate(((1.,.22),(1.19,.16),(.89,.38))):s.pose(chant(d,lambda u:b*m_*(1+.03*np.sin(np.pi*u)),((1,1),(2,.10)),1.2),t0+j*.30,g,p)
# grenouilles des rizieres, loin
for k in range(26):
    t0=(k+R.uniform(0,.9))*D/26;p=R.uniform(.5,1.2);b=R.uniform(380,520)
    for j in range(R.integers(4,10)):d=.09;t_,u=T(d);s.pose(np.sin(2*np.pi*b*t_)*(.5+.5*np.sign(np.sin(2*np.pi*62*t_)))*np.sin(np.pi*u),t0+j*.27,R.uniform(.0003,.0009),p)
# potier : planche posee, pots qui se touchent
for k in range(16):t0=R.uniform(0,D);b=R.uniform(900,1700);[s.pose((np.sin(2*np.pi*b*t_)+.5*np.sin(2*np.pi*b*1.83*t_))*np.exp(-t_*32)*np.minimum(1,t_/.002),t0+j*R.uniform(.3,.9),R.uniform(.0008,.0018),.42) for j in range(R.integers(1,3)) for t_ in(T(.25)[0],)]
s.fin('s19/son.wav',1.7,2600,.45,.65,.0387)
