from sonlib import *
s=Son(1313);R=s.R;s.vent(.0105,.0016,10)
s.bande(180,900,.0030,8,.45) # air de la vallee, feutre par la neige
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))/(1+(q/hi)**2)**p,m);return x/x.std()
def cloche(b,t,g,p,d=8.):
    t_,u=T(d);s.pose(sum(a*np.sin(2*np.pi*b*q*t_+q)*np.exp(-t_*k) for q,a,k in((.5,.7,.32),(1,1,.5),(1.19,.45,.75),(1.5,.28,.9),(2,.42,1.1),(2.52,.12,1.6),(3.01,.10,2.)))*np.minimum(1,t_/.015)*np.minimum(1,(d-t_)/1.5),t,g,p)
for t0,k in((31,3),(241,4)): # l'heure au clocher
    for j in range(k):cloche(220,t0+j*3.1,.0062,.92)
for t0,p0,p1 in((86,.30,1.27),(318,1.27,.30)): # le petit train passe au loin : roulement et joints de rail
    d=58.;t_,u=T(d);e=np.sin(np.pi*u)**1.6;x=filtre(len(u),50,330)*e;pp=p0+(p1-p0)*u;s.pose(x*np.cos(pp)/np.cos(.785),t0,.0068,.0);s.pose(x*np.sin(pp)/np.cos(.785),t0,.0068,np.pi/2)
    t=2.
    while t<d-2:
        g=.0042*np.sin(np.pi*t/d)**1.8;p=p0+(p1-p0)*t/d
        for dt in(0,.16):tt,uu=T(.10);s.pose((filtre(len(uu),200,900)*.8+np.sin(2*np.pi*150*tt))*np.exp(-tt*42)*np.minimum(1,tt/.003),t0+t+dt,g,p)
        t+=.86
    for dt in(3.5,4.35):tt,uu=T(.62);s.pose(sum(a*np.sin(2*np.pi*b*tt) for b,a in((466,1),(587,.8),(932,.18)))*np.sin(np.pi*uu)**.5,t0+dt,.0017,p0*.7+.25)
def grelots(t0,d,g,p): # traineau tres loin
    t=0
    while t<d:
        for _ in range(3):tt,u=T(.22);b=R.uniform(2300,3700);s.pose((np.sin(2*np.pi*b*tt)+.3*np.sin(2*np.pi*b*1.51*tt))*np.exp(-tt*26)*np.minimum(1,tt/.002),t0+t+R.uniform(0,.05),g*np.sin(np.pi*t/d)*R.uniform(.5,1),p+(t/d-.5)*.5)
        t+=.43 if int(t/.43)%2 else .45
grelots(168,20,.0011,.8);grelots(392,17,.0009,.6)
for t0 in(12,64,150,214,289,377): # chouette de la foret
    p=R.uniform(.35,1.2);g=R.uniform(.0022,.0042);b=R.uniform(400,470)
    for dt,d in((0,.55),(1.5,.18),(1.78,.18),(2.06,.8)):s.pose(chant(d,lambda u:b*(1+.03*np.sin(np.pi*u)-.05*u),((1,1),(2,.10)),.8),t0+dt,g,p)
for k in range(9): # paquet de neige qui glisse d'un toit
    d=R.uniform(.9,1.6);t_,u=T(d);t0=(k+R.uniform(.1,.9))*D/9;p=R.uniform(.3,1.27);s.pose(filtre(len(u),250,1300)*u**1.5*(1-u)**.6,t0,.0030,p,False);tt,uu=T(.4);s.pose(filtre(len(uu),40,170)*np.exp(-tt*13)*np.minimum(1,tt/.008),t0+d*.93,.0085,p,False)
for k in range(26): # bois du chalet qui travaille
    d=R.uniform(.04,.09);t_,u=T(d);b=R.uniform(240,620);s.pose(np.sin(2*np.pi*b*t_)*np.exp(-t_*70)*np.minimum(1,t_/.001),R.uniform(0,D),R.uniform(.002,.005),R.uniform(.3,1.27),False)
for k in range(12): # cable du telepherique : chant grave
    d=R.uniform(5,9);t_,u=T(d);b=R.uniform(98,131);s.pose((np.sin(2*np.pi*b*t_)+.4*np.sin(2*np.pi*b*2.003*t_))*np.sin(np.pi*u)**2*(.8+.2*np.sin(2*np.pi*3.1*t_)),(k+R.uniform(0,.9))*D/12,.0014,R.uniform(.7,1.2))
s.fin('s13/son.wav',2.4,1700,.32,.8,.0516)
