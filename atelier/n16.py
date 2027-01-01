from sonlib import *
s=Son(1616);R=s.R;s.vent(.0065,.0004,11)
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))**1.5/(1+(q/hi)**2)**p,m);return x/x.std()
# feuillages secs : deux arbres, rafales lentes
for c in(0,1):
    s.o[:,c]+=s.b((f/(f+1500))**2/(1+(f/5200)**2)**1.5)*s.lent(5,0,1)**1.7*.0052;s.o[:,c]+=s.b((f/(f+600))**2/(1+(f/2200)**2)**1.5)*s.lent(8,.1,1)**1.5*.0042
# souffle du geant : 42 respirations de 10 s sur la boucle, grave, lointain
P=D/42
for k in range(42):
    for a,b,lo,hi,g in((0,.44,120,420,.0062),(.46,.98,60,250,.0105)):
        d=(b-a)*P;t_,u=T(d);e=np.sin(np.pi*u**(.8 if lo>100 else .62))**1.6;x=filtre(len(u),lo,hi,1.5)*e;s.pose(x,(k+a)*P,g*R.uniform(.85,1.1),.90)
    t_,u=T(.5*P);s.pose(np.sin(2*np.pi*(46+3*np.sin(np.pi*u))*t_)*np.sin(np.pi*u)**2,(k+.47)*P,.0045,.88)
# clapotis du lac
t=0.
while t<D:
    d=R.uniform(2.6,4.5);t_,u=T(d);s.pose(filtre(len(u),250,1300)*np.sin(np.pi*u**.7)**2,t%D,R.uniform(.0012,.0030),R.uniform(.5,1.1));t+=R.uniform(3,6.5)
# rouge-gorge : phrases fines et espacees
for k in range(24):
    t0=(k+R.uniform(.05,.8))*D/24;p=R.uniform(.2,1.35);g=R.uniform(.0009,.0024);q=t0
    for j in range(R.integers(4,10)):
        d=R.uniform(.07,.22);b0=R.uniform(2300,4200);sl=R.uniform(-.25,.25);tr=R.choice((0,0,.05));s.pose(chant(d,lambda u:b0*(1+sl*u+tr*np.sin(2*np.pi*22*d*u)),((1,1),(2,.05)),.8),q,g*R.uniform(.5,1),p);q+=d+R.uniform(.02,.16)
# pic qui tambourine, tres loin
for k in range(9):
    t0=(k+R.uniform(.1,.9))*D/9;p=R.uniform(.25,1.3);n_=R.integers(9,15)
    for j in range(n_):t_,u=T(.07);s.pose((np.sin(2*np.pi*640*t_)+.5*np.sin(2*np.pi*1050*t_))*np.exp(-t_*75)*np.minimum(1,t_/.001),t0+j*.062*(1+.01*j),.0030*(1-.5*j/n_),p)
# oies qui passent
def cri(t,b,g,p):d=R.uniform(.16,.28);s.pose(chant(d,lambda u:b*(.86+.25*np.sin(np.pi*u**.6)),((1,1),(2,.7),(3,.45),(4,.22)),.7),t,g,p)
for t0,sens in((36,1),(171,0),(300,1)):
    for j in range(46):
        u=R.random();cri(t0+u*34,R.choice((330,372,415,440))*R.uniform(.97,1.03),.0019*np.sin(np.pi*u)**1.3+.0001,(.35+.9*u) if sens else (1.25-.9*u))
# hache au loin, cordes et bois
for t0 in(92,246,372):
    for j in range(R.integers(5,9)):t_,u=T(.3);s.pose((np.sin(2*np.pi*190*t_)*np.exp(-t_*26)+.35*filtre(len(t_),500,1800)*np.exp(-t_*60)),t0+j*2.3+R.uniform(-.15,.15),.0042,1.1)
def goutte(dt):
    t=0.
    while t<D:t+=R.exponential(dt);t_,u=T(.05);b=R.uniform(900,1700);s.pose(np.sin(2*np.pi*b*(1+.4*u)*t_)*np.exp(-u*5)*np.sin(np.pi*u),t%D,R.uniform(.0006,.0016),.95,False)
goutte(2.8)
s.fin('s16/son.wav',2.4,2400,.35,.85,.047)
