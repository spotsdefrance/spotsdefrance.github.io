from sonlib import *
s=Son(1212);R=s.R;s.vent(.0075,.0007,9)
def vagues(per,lo,hi,g,p,ret): # clapotis lent sur le quai : montee, reflux
    t=R.uniform(0,per)
    while t<D:
        d=R.uniform(3.6,6.);t_,u=T(d);m=len(u);q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))**1.5/(1+(q/hi)**2)**1.2,m);e=np.minimum(1,u/.30)**1.8*np.maximum(0,1-(u-.30)/.70)**1.7;s.pose(x/x.std()*np.where(u<.3,np.minimum(1,u/.30)**1.8,e),t%D,g*R.uniform(.5,1.1),p+R.uniform(-.2,.2),ret);t+=per*R.uniform(.75,1.3)
vagues(7.4,240,1500,.017,.55,False);vagues(9.1,180,1100,.016,1.05,False);vagues(5.6,300,2300,.0065,.8,True)
for c in(0,1): # cascades au loin, de l'autre cote du lagon
    s.o[:,c]+=s.b((f/(f+160))**1.5/(1+(f/620)**2)**1.3)*s.lent(19,.75,1)*.0068
    s.o[:,c]+=s.b((f/(f+1200))**2/(1+(f/3300)**2)**1.6)*s.lent(13,.5,1)*.0013
def goutt(dt,b0,b1,g0,g1): # petits clapots contre les barques
    t=0.
    while t<D:
        t+=R.exponential(dt);d=R.uniform(.05,.13);t_,u=T(d);b=R.uniform(b0,b1);s.pose(np.sin(2*np.pi*b*(1+.6*u)*t_)*np.sin(np.pi*u)*np.exp(-u*2.5),t%D,R.uniform(g0,g1),R.uniform(.3,1.27))
goutt(.42,260,620,.0010,.0042)
for k in range(17): # mouettes, tres loin
    t0=(k+R.uniform(.1,.9))*D/17;p=R.uniform(.25,1.3);g=R.uniform(.0010,.0024);b=R.uniform(850,1150);q=t0
    for j in range(R.integers(2,6)):
        d=R.uniform(.28,.55);s.pose(chant(d,lambda u:b*(.82+.40*np.sin(np.pi*np.minimum(1,u*1.25))**.7-.18*u),((1,1),(2,.42),(3,.16)),1.2),q,g*R.uniform(.7,1.1),p);q+=d+R.uniform(.10,.35)
def cloche(b,t,g,p,d=6.):
    t_,u=T(d);s.pose(sum(a*np.sin(2*np.pi*b*q*t_)*np.exp(-t_*k) for q,a,k in((.5,.5,.5),(1,1,.8),(1.2,.4,1.1),(1.5,.25,1.4),(2,.4,1.9),(2.74,.12,3.)))*np.minimum(1,t_/.012)*np.minimum(1,(d-t_)/1),t,g,p)
for t0 in(64,276): # cloches du monastere
    for j,b in enumerate((392,329.6,440,392,293.7,329.6)):cloche(b,t0+j*1.9+R.uniform(-.06,.06),.0030*R.uniform(.7,1.),.86)
for k in range(24): # greements qui tintent
    t=R.uniform(0,D);p=R.uniform(.5,1.27);b=R.uniform(1500,2300)
    for j in range(R.integers(2,6)):
        t_,u=T(.5);s.pose((np.sin(2*np.pi*b*t_)+.4*np.sin(2*np.pi*b*2.41*t_))*np.exp(-t_*13)*np.minimum(1,t_/.002),t,R.uniform(.0004,.0011),p);t+=R.uniform(.25,.9)
for k in range(14): # amarres et bois
    d=R.uniform(.7,1.4);t_,u=T(d);b=R.uniform(105,170);s.pose(np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.25*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*20*t_)),R.uniform(0,D),.0009,R.uniform(.4,1.2))
s.fin('s12/son.wav',1.9,2200,.4,.7,.0466)
